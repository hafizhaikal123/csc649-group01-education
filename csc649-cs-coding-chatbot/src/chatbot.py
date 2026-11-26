from src import config
from src.ollama_client import OllamaClient
from src.prompt_builder import build_messages
from src.retriever import QARetriever


class CodingChatbot:
    def __init__(self):
        self.retriever = QARetriever(config.DATASET_PATH)
        self.llm = OllamaClient(
            base_url=config.OLLAMA_BASE_URL,
            model=config.OLLAMA_MODEL,
            temperature=config.TEMPERATURE,
        )

    def ask(self, question: str, history: list[dict] | None = None) -> dict:
        retrieved = self.retriever.retrieve(
            question,
            top_k=config.TOP_K,
            min_score=config.SIMILARITY_THRESHOLD,
        )
        messages = build_messages(question, retrieved, history=history)
        answer = self.llm.chat(messages)
        return {
            "answer": answer,
            "sources": retrieved,
            "model": self.llm.model,
        }
