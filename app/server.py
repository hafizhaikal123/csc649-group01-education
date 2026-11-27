from flask import Flask, jsonify, render_template, request
from src.chatbot import CodingChatbot
from src.gemini_client import GeminiError
from src.ollama_client import OllamaError

app = Flask(__name__, template_folder="templates", static_folder="static")
bot = CodingChatbot()


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", model_name="Gemini + Ollama")


@app.route("/api/health", methods=["GET"])
def health():
    status = bot.health_check()
    parts = []
    if status["gemini"]["ok"]:
        parts.append("Gemini")
    if status["ollama"]["ok"]:
        parts.append("Ollama")
    status["message"] = (
        f"Ready: {' + '.join(parts)} ({status['dataset_pairs']} Q&A pairs)"
        if parts else "Neither Gemini nor Ollama is available"
    )
    return jsonify(status), (200 if status["ok"] else 503)


@app.route("/api/chat", methods=["POST"])
def chat():
    payload = request.get_json(silent=True) or {}
    question = (payload.get("question") or "").strip()
    history = payload.get("history") or []
    provider = payload.get("provider") or "auto"

    if not question:
        return jsonify({"error": "Please enter a coding question."}), 400

    try:
        result = bot.ask(question, history=history, provider=provider)
        return jsonify(result), 200
    except (GeminiError, OllamaError) as exc:
        return jsonify({"error": str(exc)}), 502