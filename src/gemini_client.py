from google import genai
from google.genai import types


class GeminiError(RuntimeError):
    """Raised when the Gemini API call fails."""


class GeminiClient:
    def __init__(self, api_key: str, model: str, temperature: float = 0.3):
        self.api_key = api_key
        self.model = model
        self.temperature = temperature
        self.client = genai.Client(api_key=api_key) if api_key else None

    def health_check(self) -> tuple[bool, str]:
        if not self.api_key:
            return False, "Missing GEMINI_API_KEY in .env"
        return True, f"Gemini API Ready ({self.model})"

    def chat(self, messages: list[dict]) -> str:
        if not self.client:
            raise GeminiError("GEMINI_API_KEY is not set in .env.")

        system_text = ""
        contents = []
        for msg in messages:
            role = msg["role"]
            text = msg["content"]
            if role == "system":
                system_text = text
            else:
                g_role = "model" if role == "assistant" else "user"
                contents.append(types.Content(role=g_role, parts=[types.Part.from_text(text=text)]))

        try:
            res = self.client.models.generate_content(
                model=self.model,
                contents=contents,
                config=types.GenerateContentConfig(
                    system_instruction=system_text,
                    temperature=self.temperature,
                ),
            )
            return (res.text or "").strip()
        except Exception as exc:
            raise GeminiError(f"Gemini API request failed: {exc}") from exc