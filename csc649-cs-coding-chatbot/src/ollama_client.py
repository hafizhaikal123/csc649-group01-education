import requests


class OllamaError(RuntimeError):
    """Raised when the local Ollama server cannot be reached or returns an error."""


class OllamaClient:
    def __init__(self, base_url: str, model: str, temperature: float = 0.3, timeout: int = 120):
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.temperature = temperature
        self.timeout = timeout

    def health_check(self) -> tuple[bool, str]:
        try:
            res = requests.get(f"{self.base_url}/api/tags", timeout=5)
            res.raise_for_status()
            models = [m.get("name", "") for m in res.json().get("models", [])]
            if any(self.model in m for m in models):
                return True, f"Connected to Ollama ({self.model})"
            return False, f"Ollama is running, but model '{self.model}' was not found. Run: ollama pull {self.model}"
        except requests.RequestException as exc:
            return False, f"Cannot reach Ollama at {self.base_url}. Make sure Ollama is running. ({exc})"

    def chat(self, messages: list[dict]) -> str:
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {"temperature": self.temperature},
        }
        try:
            res = requests.post(
                f"{self.base_url}/api/chat",
                json=payload,
                timeout=self.timeout,
            )
            res.raise_for_status()
            data = res.json()
            return data.get("message", {}).get("content", "").strip()
        except requests.RequestException as exc:
            raise OllamaError(
                f"Failed to get a response from Ollama ({self.model}). "
                f"Check that Ollama is running locally. Details: {exc}"
            ) from exc
