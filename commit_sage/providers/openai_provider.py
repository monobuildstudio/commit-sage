import httpx

from .base import AIProvider

_PROMPT_TEMPLATE = (
    "You are an expert software developer. Generate a Conventional Commit message "
    "for the following git diff.\n"
    "Rules:\n"
    "1. First line: `type(scope): short description` (max 72 chars).\n"
    "2. Blank line.\n"
    "3. Body: 2-3 bullet points summarizing the changes.\n"
    "Do not include any markdown formatting like ``` or backticks. "
    "Just return the raw text.\n\n"
    "Git Diff:\n{diff}"
)


class OpenAIProvider(AIProvider):
    """OpenAI provider implementation."""

    API_URL = "https://api.openai.com/v1/chat/completions"
    MODEL = "gpt-3.5-turbo"

    def generate_commit(self, diff: str) -> str:
        """Generate a commit message using OpenAI's Chat API."""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a helpful assistant that writes conventional commit messages.",
                },
                {
                    "role": "user",
                    "content": _PROMPT_TEMPLATE.format(diff=diff),
                },
            ],
            "temperature": 0.3,
            "max_tokens": 250,
        }

        try:
            with httpx.Client(timeout=30.0) as client:
                response = client.post(self.API_URL, headers=headers, json=payload)
                response.raise_for_status()
                data = response.json()
                return data["choices"][0]["message"]["content"].strip()
        except httpx.HTTPStatusError as e:
            raise RuntimeError(
                f"OpenAI API error: {e.response.status_code} - {e.response.text}"
            )
        except Exception as e:
            raise RuntimeError(f"Failed to connect to OpenAI API: {e}")
