from src import config
from src.gemini_client import GeminiClient, GeminiError
from src.ollama_client import OllamaClient, OllamaError
from src.prompt_builder import build_messages
from src.retriever import QARetriever


class CodingChatbot:
    def __init__(self):
        self.retriever = QARetriever(config.DATASET_PATH)
        self.gemini = GeminiClient(
            api_key=config.GEMINI_API_KEY,
            model=config.GEMINI_MODEL,
            temperature=config.TEMPERATURE,
        )
        self.ollama = OllamaClient(
            base_url=config.OLLAMA_BASE_URL,
            model=config.OLLAMA_MODEL,
            temperature=config.TEMPERATURE,
        )

    def health_check(self) -> dict:
        g_ok, g_msg = self.gemini.health_check()
        o_ok, o_msg = self.ollama.health_check()
        return {
            "ok": g_ok or o_ok,
            "gemini": {"ok": g_ok, "message": g_msg, "model": self.gemini.model},
            "ollama": {"ok": o_ok, "message": o_msg, "model": self.ollama.model},
            "dataset_pairs": len(self.retriever.records),
        }

    def ask(self, question: str, history: list[dict] | None = None, provider: str | None = None) -> dict:
        mode = (provider or config.LLM_PROVIDER).lower()
        retrieved = self.retriever.retrieve(
            question,
            top_k=config.TOP_K,
            min_score=config.SIMILARITY_THRESHOLD,
        )
        messages = build_messages(
            question,
            retrieved,
            history=history,
            total_pairs=len(self.retriever.records),
        )
        if mode == "ollama":
            answer = self.ollama.chat(messages)
            return {"answer": answer, "sources": retrieved, "model": f"Ollama ({self.ollama.model})"}

        if mode == "gemini":
            answer = self.gemini.chat(messages)
            return {"answer": answer, "sources": retrieved, "model": f"Gemini ({self.gemini.model})"}

        try:
            answer = self.gemini.chat(messages)
            return {"answer": answer, "sources": retrieved, "model": f"Gemini ({self.gemini.model})"}
        except GeminiError:
            answer = self.ollama.chat(messages)
            return {"answer": answer, "sources": retrieved, "model": f"Ollama fallback ({self.ollama.model})"}