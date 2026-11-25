import os
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

BASE_DIR = Path(__file__).resolve().parent.parent

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5-coder:3b")
DATASET_PATH = BASE_DIR / os.getenv("DATASET_PATH", "data/chatbot_dataset.csv")
TOP_K = int(os.getenv("TOP_K", "3"))
SIMILARITY_THRESHOLD = float(os.getenv("SIMILARITY_THRESHOLD", "0.12"))
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.3"))
FLASK_PORT = int(os.getenv("FLASK_PORT", "5000"))
