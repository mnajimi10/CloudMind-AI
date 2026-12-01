
import httpx


class OllamaLLM:

    def __init__(
        self,
        model: str = "qwen2.5:3b",
        base_url: str = "http://localhost:11434",
    ):
        self.model = model
        self.base_url = base_url.rstrip("/")

    def generate(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:

        url = f"{self.base_url}/api/chat"

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                },
            ],
            "stream": False,
            "options": {
                "temperature": 0.2,
            },
        }

        try:
            response = httpx.post(
                url,
                json=payload,
                timeout=120.0,
            )

            response.raise_for_status()

        except httpx.HTTPError as exc:
            raise RuntimeError(
                f"LLM request failed: {exc}"
            ) from exc

        data = response.json()

        answer = data.get("message", {}).get("content", "")

        if not answer.strip():
            raise RuntimeError("The LLM returned an empty response.")

        return answer.strip()
