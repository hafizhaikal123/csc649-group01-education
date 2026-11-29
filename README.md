# CodeBuddy: Academic & Technical Coding Chatbot for CS Undergraduates

> A domain-specific coding chatbot built for Computer Science undergraduates using a custom 30-pair Q&A dataset, TF-IDF context retrieval and a hybrid LLM backend combining the Google Gemini API with local Ollama (Qwen).

## 1. Team Members & Roles

| Full Name                                 | Student ID | GitHub Username  | Assigned Role          | Primary Repository Ownership                                  |
| :---------------------------------------- | :--------- | :--------------- | :--------------------- | :------------------------------------------------------------ |
| Muhammad Hafiz Haikal Bin Syariful Azri   | 2024242938 | `hafizhaikal123` | **Project Leader**     | `README.md`, `tests/`, `docs/`, Issues & Project Board        |
| Muhammad Faiz Ikmal Bin Omar              | 2024806812 | `fzikml`         | **Domain Specialist**  | `data/` (custom CSV dataset, data notes, prompts, test cases) |
| Darman Hassim Bin Mastal                  | 2024223424 | `Darman-Hassim`  | **Backend Developer**  | `src/` (TF-IDF retriever, Gemini API & Ollama integration)    |
| Faiz Ikmal / Hafiz Haikal / Darman Hassim | -          | -                | **Frontend Developer** | `app/` (Flask server, web chat UI, provider switcher)         |

## 2. Domain & Custom Dataset

### 2.1 Domain Overview

- **Target Audience:** University Computer Science undergraduates.
- **Coding Scope:** Focused strictly on hands-on programming and technical CS topics across 6 core areas:
  1. **Python** (lists vs tuples, comprehensions, dictionaries, generators, CSV I/O)
  2. **Java & OOP** (String comparison, ArrayList, overloading vs overriding, abstract classes vs interfaces, `NullPointerException`)
  3. **Data Structures & Algorithms** (binary search, stacks and queues, BFS vs DFS, memoization, hash table collisions)
  4. **C & C++** (pointers, segmentation fault debugging with `gdb`, `malloc`/`free`, pass by reference)
  5. **SQL & Databases** (`INNER JOIN` vs `LEFT JOIN`, `WHERE` vs `HAVING`, parameterized queries, key constraints)
  6. **Web, APIs & Git** (Flask JSON endpoints, HTTP `GET` vs `POST`, JavaScript `async`/`await`, `git merge` vs `rebase`, resolving merge conflicts)

### 2.2 Dataset Description

- **File Location:** `data/chatbot_dataset.csv` (see `data/DATA_SOURCE.md` for provenance notes).
- **Format:** Standard 2-column CSV (`Question`, `Answer`) containing 30 vetted coding question-and-answer pairs with runnable code examples.
- **Data Rules Compliance:** Written and reviewed by the group specifically for CSC649. Verified to contain no personal identifiable information (PII), student records or copied copyrighted material.

## 3. System Architecture

```mermaid
flowchart LR
    A[CS Student / Browser] -->|POST /api/chat| B[Flask Web UI: app/]
    B --> C[Hybrid Chatbot Engine: src/chatbot.py]
    C -->|TF-IDF Cosine Match| D[(Custom Dataset: data/chatbot_dataset.csv)]
    D -->|Top-3 Relevant Q&A Pairs| C
    C -->|System Prompt + Context| E{LLM Router}
    E -->|Primary / Cloud| F[Google Gemini API]
    E -->|Fallback / Local| G[Ollama: qwen2.5-coder]
    F --> C
    G --> C
    C -->|Answer + Matched References| B
    B -->|Rendered Code & Citations| A
```

### 3.1 Pipeline Flow

1. **Input:** A student submits a coding question (or clicks a quick prompt chip) in the Flask web interface and chooses a mode (`Auto`, `Gemini API` or `Ollama Local`).
2. **Retrieval (`src/retriever.py`):** Computes TF-IDF vectors and cosine similarity across `data/chatbot_dataset.csv` (UTF-8 BOM safe) to fetch up to 3 matching Q&A pairs above the similarity threshold (`0.12`).
3. **Prompt & Context Injection (`src/prompt_builder.py`):** Injects the retrieved reference pairs, dataset metadata and recent conversation history into a CS coding system prompt with out-of-domain guardrails.
4. **Hybrid Inference (`src/chatbot.py`):** Routes the prompt to Google Gemini API (`src/gemini_client.py`) by default and automatically falls back to local Ollama (`src/ollama_client.py`) if Gemini is unavailable or offline.
5. **Output Display (`app/`):** Renders formatted code blocks along with a collapsible list of matched dataset references and their similarity scores.

## 4. Model Details

- **Primary Model (Cloud):** Google Gemini API (`gemini-3.5-flash-lite`) via the official `google-genai` Python SDK.
  - **Why chosen:** Fast responses, strong code explanation quality, zero local GPU requirement for teammates and a free developer tier suitable for student projects.
- **Secondary / Fallback Model (Local):** Ollama running `qwen2.5-coder:7b` (or `qwen2.5-coder:3b` on lighter laptops) via `http://localhost:11434/api/chat`.
  - **Why chosen:** Provides offline reliability and privacy during live demos if internet access drops or cloud API demand spikes.
- **Key Parameters:**
  - `temperature`: `0.3`
  - `top_k`: `3`
  - `similarity_threshold`: `0.12`

## 5. Repository Structure

```text
.
├── app/
│   ├── server.py             # Flask routes (/, /api/chat, /api/health)
│   ├── templates/index.html  # Chat UI with prompt chips & model switcher
│   └── static/               # style.css and chat.js
├── data/
│   ├── chatbot_dataset.csv   # 30 custom CS coding Q&A pairs
│   └── DATA_SOURCE.md        # Dataset origin and compliance note
├── docs/
│   └── KBG Declaration/
│       ├── PEER EVALUATION - CSC649 - Group CodeBuddy.pdf
│       ├── Perisytiharan_KBG_2024223424.pdf
│       ├── Perisytiharan_KBG_2024242938.pdf
│       └── Perisytiharan_KBG_2024806812.pdf
├── src/
│   ├── config.py             # Environment variable loader
│   ├── retriever.py          # TF-IDF cosine similarity retriever
│   ├── prompt_builder.py     # CS system prompt and context injection
│   ├── gemini_client.py      # Google Gemini API client with retry handling
│   ├── ollama_client.py      # Local Ollama REST client
│   └── chatbot.py            # Hybrid Gemini + Ollama router
├── tests/
│   ├── sample_questions.json # In-domain and out-of-domain test cases
│   ├── test_retrieval.py     # Automated unittest suite
│   └── test_live_ollama.py   # Live model evaluation script
├── .env.example              # Environment variable template (no real keys)
├── .gitignore                # Excludes .env, .venv/, __pycache__/ and models
├── requirements.txt          # Python dependencies
└── README.md
```

## 6. How to Run

### Prerequisites

- Python 3.10 or higher
- A Google Gemini API key from Google AI Studio (for cloud mode)
- Optional: Ollama installed locally with `ollama pull qwen2.5-coder:7b` (for local/fallback mode)

### Step 1: Clone the Repository

```bash
git clone https://github.com/hafizhaikal123/csc649-group01-education.git
cd csc649-group01-education
```

### Step 2: Create a Virtual Environment and Install Dependencies

```powershell
# Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
```

```bash
# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Step 3: Configure Environment Variables

Copy `.env.example` to `.env`:

```powershell
Copy-Item .env.example .env
```

Update `.env` with your settings:

```env
LLM_PROVIDER=auto
GEMINI_API_KEY=gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=qwen2.5-coder:7b
DATASET_PATH=data/chatbot_dataset.csv
TOP_K=3
SIMILARITY_THRESHOLD=0.12
TEMPERATURE=0.3
```

### Step 4: Start the Web App

On Windows (using Waitress WSGI server):

```powershell
.\.venv\Scripts\python -m waitress --host=127.0.0.1 --port=8080 app.server:app
```

Then open `http://127.0.0.1:8080` in your browser.

### Step 5: Run Automated Tests

```powershell
.\.venv\Scripts\python -m unittest tests/test_retrieval.py -v
```

## 7. Demonstration

- **Video Walkthrough (2–4 minutes):** `https://drive.google.com/drive/folders/1HqeUlVsytOm3EMNSwfWlK9eO07IhFmzw?usp=sharing`
- **Screenshots:** Stored in `docs/` and embedded in the final presentation slides.

## 8. Limitations

- **Lexical Retrieval:** TF-IDF matches shared keywords, so heavily paraphrased questions using completely different terminology may score below the threshold and rely on the LLM's general CS knowledge.
- **No Code Execution Sandbox:** The chatbot explains concepts and provides code snippets, but it does not compile or execute student code.
- **API & Hardware Constraints:** Cloud Gemini requests are subject to free-tier rate limits and occasional `503` demand spikes, while local Ollama inference speed depends on the host laptop's RAM and CPU/GPU.
- **Strict Coding Scope:** Non-coding topics and private university administrative queries (such as personal grades or exam papers) are intentionally out of scope.

## 9. GenAI Use Declaration

This project follows **Tahap 3: Kolaborasi Hibrid (31–60%)** under the FSKM GenAI guidelines:

- **How GenAI Was Used:** Assisted with drafting initial Q&A dataset entries, starter Flask/Python boilerplate, troubleshooting environment issues and refining documentation structure.
- **Group Ownership:** All architecture decisions, hybrid Gemini + Ollama integration, dataset verification, unit testing, GitHub workflow (issues, branches, pull request reviews) and presentation deliverables were implemented, reviewed and tested by the group members.
- **FSKM GenAI Declaration:** Completed at [https://kbg-pelajar-fskm.web.app](https://kbg-pelajar-fskm.web.app).
