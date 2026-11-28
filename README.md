# CS-Assist: Academic & Technical Chatbot for CS Undergraduates

> A domain-specific AI assistant built for university Computer Science students to provide instant guidance on core curriculum concepts, programming lab troubleshooting, and academic project workflows.

---

## 1. Team Members & Roles

| Full Name | Student ID | GitHub Username | Assigned Role | Primary Repository Ownership |
| :--- | :--- | :--- | :--- | :--- |
| Muhammad Hafiz Haikal Bin Syariful Azri | 2024242938 | `hafizhaikal123` | **Project Leader** | `README.md`, `tests/`, `docs/`, Project Board |
| Muhammad Faiz Ikmal Bin Omar | 2024806812 | `fzikml` | **Domain Specialist** | `data/` (Data folder, the prompts, test cases) |
| Darman Hassim Bin Mastal | 2024223424 | `Darman-Hassim` | **Backend Developer** | `src/` (LLM integration, retrieval logic, prompts) |
| Faiz Ikmal/Hafiz Haikal/Darman Hassim | - | - | **Frontend Developer** | `app/` (User interface, chat components, state) |

---

## 2. Domain & Custom Dataset

### 2.1 Domain Overview
* **Target Audience:** University Computer Science undergraduates (Diploma / Degree levels).
* **Focus Areas:**
  1. **Core CS Fundamentals:** Data structures, algorithms, object-oriented programming (OOP), relational databases, and operating system basics.
  2. **Academic & Lab Workflow:** Common compiler/environment setup errors, Git version control issues, assignment submission formatting rules.
  3. **Curriculum & Project Guidelines:** FYP milestone expectations, software engineering methodology selection, code documentation standards.

### 2.2 Dataset Description
* **File Location:** `data/chatbot_dataset.csv`
* **Format:** Standard 2-column CSV (`Question`, `Answer`) with 30+ vetted question-answer pairs.
* **Source & Provenance:**
  * Derived from public academic CS syllabus, standardized university CS curriculum handbooks, and accredited open-source technical education documentation.
  * Verified to be free of personal identifiable information (PII), student identification records, private university exam material, or copyrighted content.

---

## 3. System Architecture

The chatbot combines domain-specific prompt engineering and custom knowledge retrieval (Context Injection) with an LLM inference API.

```mermaid
flowchart LR
    A[Student / User] -->|Prompt Query| B[Frontend UI: Streamlit]
    B -->|User Question| C[Backend Engine: src/]
    C -->|Query Matching| D[(Custom Dataset: data/chatbot_dataset.csv)]
    D -->|Relevant Context Answer| C
    C -->|Augmented Prompt + Context| E[LLM API: Google Gemini]
    E -->|Generated Response| C
    C -->|Filtered & Formatted Output| B
    B -->|Render Message| A
```

### 3.1 Pipeline Flow
1. **Input:** Student enters a CS-related question through the UI.
2. **Retrieval & Matching:** The backend searches `data/chatbot_dataset.csv` for the most relevant domain knowledge entry.
3. **Context Injection:** The retrieved custom answer is injected into a structured system prompt template alongside the user's prompt.
4. **LLM Inference:** The API processes the combined prompt and generates an accurate, hallucination-resistant explanation tailored to university students.
5. **Output Display:** The response is returned and rendered dynamically in the chat interface.

---

## 4. Model Details

* **Model / Provider:** Google Gemini API (`gemini-1.5-flash` / `gemini-2.5`)
* **Selection Justification:**
  * Fast inference response times suitable for interactive chat applications.
  * Robust instruction-following and context-injection handling.
  * Accessible free tier with sufficient quota for academic project development and testing.
* **Key Generation Parameters:**
  * `temperature`: `0.3` (keeps answers deterministic, factual, and strictly aligned with CS academic standards)
  * `top_p`: `0.95`
  * `max_output_tokens`: `1024`

---

## 5. How to Run

### Prerequisites
* Python 3.10 or higher
* Git
* Valid Google Gemini API Key

### Step 1: Clone the Repository
```bash
git clone https://github.com/[your-org-or-username]/csc649-groupNN-cs-assist.git
cd csc649-groupNN-cs-assist
```

### Step 2: Create and Activate Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables
Copy the example environment file and insert your API key:
```bash
cp .env.example .env
```
Edit `.env`:
```env
GEMINI_API_KEY=your_actual_gemini_api_key_here
```

### Step 5: Launch the Application
```bash
streamlit run app/main.py
```

---

## 6. Demonstration

* **Video Walkthrough (2–4 minutes):** `[Insert YouTube / Google Drive Demo Link Here]`
* **Demo Video File:** Located in `docs/demo_recording.mp4` (or embedded in presentation slides).
* **UI Preview:**

*(Screenshots will be added in `docs/screenshots/`)*

---

## 7. Limitations & Edge Cases

1. **Knowledge Boundary:** The chatbot's factual accuracy is bounded by the custom CS dataset and general undergraduate CS curricula. It cannot answer questions regarding private department matters, individual marks, or proprietary exam papers.
2. **Code Execution:** The bot provides static code examples and architectural explanations; it does not execute, compile, or run student code directly.
3. **Potential Hallucinations:** When prompted with highly specialized, non-standard university-specific elective modules outside the dataset, the LLM may revert to general knowledge.

---

## 8. GenAI Collaboration Declaration

This project complies with the **Tahap 3 — Kolaborasi Hibrid (31–60%)** guidelines of the FSKM GenAI policy:
* **Tools Utilized:** GenAI tools were utilized for drafting initial prompt skeletons, syntax boilerplate, and brainstorming test scenarios.
* **Human Ownership:** All architectural choices, custom dataset curations, repository management, unit test validations, and presentation materials were manually implemented, reviewed, and verified by the group members.
* **FSKM Declaration Submission:** Completed at [https://kbg-pelajar-fskm.web.app](https://kbg-pelajar-fskm.web.app).