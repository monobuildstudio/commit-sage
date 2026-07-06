import os

import click
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel

from .git_utils import get_staged_diff, run_git_commit, truncate_diff
from .providers import get_provider

console = Console()


@click.command()
@click.option(
    "--commit",
    "auto_commit",
    is_flag=True,
    help="Automatically run git commit with the generated message.",
)
@click.option(
    "--dry-run",
    "dry_run",
    is_flag=True,
    help="Generate and show the message, but do not commit.",
)
def main(auto_commit: bool, dry_run: bool) -> None:
    """Commit Sage: Generate Conventional Commit messages using AI."""
    load_dotenv()

    api_key = os.getenv("COMMIT_SAGE_API_KEY")
    if not api_key:
        console.print("[bold red]Error:[/bold red] COMMIT_SAGE_API_KEY is not set.")
        console.print("Add it to your .env file or export it in your shell.")
        raise click.Abort()

    provider_name = os.getenv("COMMIT_SAGE_PROVIDER", "openai").lower()

    diff = get_staged_diff()
    if not diff:
        console.print(
            "[bold red]Error:[/bold red] No staged changes found. Run `git add` first."
        )
        raise click.Abort()

    diff, was_truncated = truncate_diff(diff)
    if was_truncated:
        console.print(
            "[bold yellow]Notice:[/bold yellow] "
            "Diff exceeded 4 000 characters and was truncated."
        )

    console.print("[bold yellow]Analyzing staged changes...[/bold yellow]")

    try:
        provider = get_provider(provider_name, api_key)
        message = provider.generate_commit(diff)
    except ValueError as e:
        console.print(f"[bold red]Configuration Error:[/bold red] {e}")
        raise click.Abort()
    except RuntimeError as e:
        console.print(f"[bold red]API Error:[/bold red] {e}")
        raise click.Abort()
    except Exception as e:
        console.print(f"[bold red]Unexpected Error:[/bold red] {e}")
        raise click.Abort()

    console.print(
        Panel(
            message,
            title="[bold green]Generated Commit Message[/bold green]",
            border_style="green",
        )
    )

    if dry_run:
        console.print("[dim]Dry run — exiting without committing.[/dim]")
        return

    if auto_commit:
        if click.confirm("Commit with this message?", default=True):
            try:
                run_git_commit(message)
                console.print("[bold green]✓ Committed successfully![/bold green]")
            except RuntimeError as e:
                console.print(f"[bold red]Commit Error:[/bold red] {e}")
        else:
            console.print("[dim]Commit aborted.[/dim]")
    else:
        console.print(
            "[dim]Tip: use --commit to apply this message after confirmation.[/dim]"
        )


if __name__ == "__main__":
    main()
