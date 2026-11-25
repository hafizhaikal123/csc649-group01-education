# CodeBuddy (CSC649 Group Project)

An academic and technical coding chatbot built for Computer Science undergraduates using a custom 30-pair coding Q&A dataset, TF-IDF retrieval and a local Qwen LLM served via Ollama.

## Team

| Name | GitHub username | Role |
| :--- | :--- | :--- |
| Hafiz | [your-github-username] | Project Leader |
| [Member 2 Name] | [member2-username] | Frontend Developer |
| [Member 3 Name] | [member3-username] | Backend Developer / Model Integrator |
| [Member 4 Name] | [member4-username] | Domain Specialist |

## Domain and dataset

- **Domain:** Academic & Technical Chatbot for Computer Science Undergraduates (coding focus only).
- **Dataset:** `data/cs_coding_qa.csv` containing 30 custom Question and Answer pairs across Python, Java and OOP, Data Structures and Algorithms, C and C++, SQL and Databases, Web APIs and Git.
- **Source:** Authored and verified by the group for CSC649 with no personal data or copied copyrighted text. See `data/DATA_SOURCE.md`.

## Architecture

`Custom CSV Dataset (data/) -> TF-IDF Cosine Retriever (src/retriever.py) -> Context-Injected Prompt (src/prompt_builder.py) -> Local Ollama Qwen Model (src/ollama_client.py) -> Flask Web UI (app/)`

See `docs/architecture.md` for the full system flow diagram.

## Model

- **Runtime:** Local Ollama server (`http://localhost:11434/api/chat`).
- **Model:** `qwen2.5-coder:7b` (configurable in `.env`; smaller machines can use `qwen2.5-coder:3b` or `qwen2.5:3b`).
- **Why chosen:** Runs 100% locally with zero API cost, strong code generation accuracy and straightforward REST integration.
- **Main parameters:** `temperature=0.3`, `top_k=3`, `similarity_threshold=0.12`.

## How to run

1. **Install Ollama and pull Qwen:**
   ```bash
   ollama pull qwen2.5-coder:7b
   ```
2. **Create a virtual environment and install dependencies:**
   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\activate
   # macOS/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. **Configure environment variables:**
   ```bash
   cp .env.example .env
   ```
4. **Start the Flask web app:**
   ```bash
   python -m app.server
   ```
   Open `http://127.0.0.1:5000` in your browser.
5. **Run automated tests:**
   ```bash
   python -m unittest tests/test_retrieval.py -v
   ```

## Demo

- [Insert link to 2–4 minute demo video here]
- Add UI screenshots inside `docs/`.

## Limitations

- Retrieval uses TF-IDF lexical matching, so heavy paraphrasing with completely different terms may miss a dataset entry.
- Local inference speed depends on the laptop's RAM and GPU/CPU.
- Responses are scoped to CS coding topics and do not execute user code in a sandbox.

## GenAI use

- This project follows Tahap 3 (Kolaborasi Hibrid, 31–60%) under the FSKM GenAI guidelines.
- GenAI was used to assist with dataset drafting, starter boilerplate and debugging support; all code, prompts and tests were reviewed, customized and tested by the group.
