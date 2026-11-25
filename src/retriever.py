import csv
import math
import re
from collections import Counter
from pathlib import Path

# basic english stopwords so retrieval focuses on coding terms
STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "do", "does",
    "for", "from", "how", "i", "if", "in", "is", "it", "me", "my", "of",
    "on", "or", "should", "show", "that", "the", "to", "use", "what",
    "when", "why", "with", "you", "your",
}


def tokenize(text: str) -> list[str]:
    # keep symbols like c++ or == intact where helpful, split on punctuation/spaces
    cleaned = text.lower()
    tokens = re.findall(r"[a-z0-9_+#.=]+", cleaned)
    return [t for t in tokens if t not in STOPWORDS and len(t) > 1]


class QARetriever:
    """Simple TF-IDF + cosine similarity retriever over the CSV Q&A dataset."""

    def __init__(self, csv_path: Path):
        self.csv_path = Path(csv_path)
        self.records: list[dict[str, str]] = []
        self.doc_tf: list[Counter] = []
        self.idf: dict[str, float] = {}
        self._load_and_index()

    def _load_and_index(self) -> None:
        with open(self.csv_path, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                q = (row.get("Question") or row.get("question") or "").strip()
                a = (row.get("Answer") or row.get("answer") or "").strip()
                if q and a:
                    self.records.append({"question": q, "answer": a})

        # index question + answer text so coding keywords in either match
        df: Counter = Counter()
        for rec in self.records:
            tokens = tokenize(rec["question"] + " " + rec["answer"])
            tf = Counter(tokens)
            self.doc_tf.append(tf)
            for term in tf:
                df[term] += 1

        total_docs = max(len(self.records), 1)
        self.idf = {
            term: math.log((total_docs + 1) / (count + 1)) + 1.0
            for term, count in df.items()
        }

    def _tfidf_vector(self, tf: Counter) -> dict[str, float]:
        return {term: freq * self.idf.get(term, 1.0) for term, freq in tf.items()}

    @staticmethod
    def _cosine_similarity(v1: dict[str, float], v2: dict[str, float]) -> float:
        common = set(v1.keys()) & set(v2.keys())
        if not common:
            return 0.0
        dot = sum(v1[k] * v2[k] for k in common)
        norm1 = math.sqrt(sum(val * val for val in v1.values()))
        norm2 = math.sqrt(sum(val * val for val in v2.values()))
        if norm1 == 0.0 or norm2 == 0.0:
            return 0.0
        return dot / (norm1 * norm2)

    def retrieve(self, query: str, top_k: int = 3, min_score: float = 0.12) -> list[dict]:
        q_tokens = tokenize(query)
        if not q_tokens:
            return []

        q_vec = self._tfidf_vector(Counter(q_tokens))
        scored = []
        for idx, doc_tf in enumerate(self.doc_tf):
            d_vec = self._tfidf_vector(doc_tf)
            score = self._cosine_similarity(q_vec, d_vec)
            if score >= min_score:
                scored.append(
                    {
                        "question": self.records[idx]["question"],
                        "answer": self.records[idx]["answer"],
                        "score": round(score, 4),
                    }
                )

        scored.sort(key=lambda item: item["score"], reverse=True)
        return scored[:top_k]
