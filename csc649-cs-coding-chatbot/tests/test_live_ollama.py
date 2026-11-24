"""Run this script while Ollama is running locally to evaluate live chatbot answers."""
import json
from pathlib import Path
from src.chatbot import CodingChatbot

SAMPLES_FILE = Path(__file__).parent / "sample_questions.json"


def main():
    bot = CodingChatbot()
    ok, status_msg = bot.llm.health_check()
    print(status_msg)
    if not ok:
        return

    samples = json.loads(SAMPLES_FILE.read_text(encoding="utf-8"))
    for idx, item in enumerate(samples, start=1):
        q = item["question"]
        result = bot.ask(q)
        ans_lower = result["answer"].lower()
        matched = [kw for kw in item["expected_keywords"] if kw.lower() in ans_lower]
        print(f"\n[{idx}] Q: {q}")
        print(f"    Retrieved refs: {len(result['sources'])} | Matched keywords: {matched}")
        print(f"    Answer preview: {result['answer'][:220].replace(chr(10), ' ')}...")


if __name__ == "__main__":
    main()
