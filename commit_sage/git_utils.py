import subprocess
from typing import Optional, Tuple


def get_staged_diff() -> Optional[str]:
    """Get the currently staged git diff.

    Returns:
        The diff string if there are staged changes, None otherwise.
    """
    try:
        result = subprocess.run(
            ["git", "diff", "--staged"],
            capture_output=True,
            text=True,
            check=True,
        )
        diff = result.stdout
        if not diff.strip():
            return None
        return diff
    except subprocess.CalledProcessError:
        return None
    except FileNotFoundError:
        raise RuntimeError("Git is not installed or not found in PATH.")


def truncate_diff(diff: str, max_length: int = 4000) -> Tuple[str, bool]:
    """Truncate diff if it exceeds max_length.

    Returns:
        A tuple of (truncated_diff, was_truncated).
    """
    if len(diff) > max_length:
        return diff[:max_length], True
    return diff, False


def run_git_commit(message: str) -> None:
    """Run git commit with the given message."""
    try:
        subprocess.run(
            ["git", "commit", "-m", message],
            check=True,
        )
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Git commit failed: {e}")
