import httpx

from .base import AIProvider

_PROMPT_TEMPLATE = (
    "Generate a Conventional Commit message for the following git diff.\n"
    "Rules:\n"
    "1. First line: `type(scope): short description` (max 72 chars).\n"
    "2. Blank line.\n"
    "3. Body: 2-3 bullet points summarizing the changes.\n"
    "Do not include any markdown formatting like ``` or backticks. "
    "Just return the raw text.\n\n"
    "Git Diff:\n{diff}"
)

_BASE_URL = (
    "https://generativelanguage.googleapis.com"
    "/v1beta/models/gemini-1.5-flash:generateContent"
)


class GeminiProvider(AIProvider):
    """Google Gemini provider implementation."""

    def generate_commit(self, diff: str) -> str:
        """Generate a commit message using Gemini's generateContent API."""
        url = f"{_BASE_URL}?key={self.api_key}"
        headers = {"Content-Type": "application/json"}
        payload = {
            "contents": [
                {"parts": [{"text": _PROMPT_TEMPLATE.format(diff=diff)}]}
            ]
        }

        try:
            with httpx.Client(timeout=30.0) as client:
                response = client.post(url, headers=headers, json=payload)
                response.raise_for_status()
                data = response.json()
                return data["candidates"][0]["content"]["parts"][0]["text"].strip()
        except httpx.HTTPStatusError as e:
            raise RuntimeError(
                f"Gemini API error: {e.response.status_code} - {e.response.text}"
            )
        except Exception as e:
            raise RuntimeError(f"Failed to connect to Gemini API: {e}")
