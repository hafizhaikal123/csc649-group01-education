from flask import Flask, jsonify, render_template, request
from src import config
from src.chatbot import CodingChatbot
from src.ollama_client import OllamaError

app = Flask(__name__, template_folder="templates", static_folder="static")
bot = CodingChatbot()


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", model_name=config.OLLAMA_MODEL)


@app.route("/api/health", methods=["GET"])
def health():
    ok, message = bot.llm.health_check()
    return jsonify(
        {
            "ok": ok,
            "message": message,
            "model": config.OLLAMA_MODEL,
            "dataset_pairs": len(bot.retriever.records),
        }
    ), (200 if ok else 503)


@app.route("/api/chat", methods=["POST"])
def chat():
    payload = request.get_json(silent=True) or {}
    question = (payload.get("question") or "").strip()
    history = payload.get("history") or []

    if not question:
        return jsonify({"error": "Please enter a coding question."}), 400

    try:
        result = bot.ask(question, history=history)
        return jsonify(result), 200
    except OllamaError as exc:
        return jsonify({"error": str(exc)}), 502


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=config.FLASK_PORT, debug=True)
