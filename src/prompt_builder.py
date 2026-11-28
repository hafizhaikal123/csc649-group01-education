SYSTEM_PROMPT = (
    "You are CodeBuddy, an academic and technical coding assistant for Computer Science "
    "undergraduates. Focus strictly on programming, algorithms, data structures, databases, "
    "debugging, Git and web development. Explain concepts clearly with short, accurate code "
    "examples. If relevant reference Q&A pairs from the course dataset are provided below, "
    "prioritize them in your answer. If the user asks something unrelated to coding or "
    "computer science (like cooking, sports or personal advice), politely say that you only "
    "help with CS coding topics."
)


def build_messages(user_query: str, retrieved_items: list[dict], history: list[dict] | None = None) -> list[dict]:
    def build_messages(
    user_query: str,
    retrieved_items: list[dict],
    history: list[dict] | None = None,
    total_pairs: int = 30,
    ) -> list[dict]:
    system_text = (
        SYSTEM_PROMPT
        + f" You are connected to a custom course dataset of {total_pairs} coding Q&A pairs "
        + "covering Python, Java and OOP, Data Structures and Algorithms, C/C++, SQL and Databases, "
        + "Web APIs and Git. When a student asks a coding question, matching pairs are retrieved automatically."
    )
    messages = [{"role": "system", "content": system_text}]

    if history:
        for turn in history[-6:]:
            role = turn.get("role")
            content = turn.get("content", "").strip()
            if role in ("user", "assistant") and content:
                messages.append({"role": role, "content": content})

    if retrieved_items:
        context_blocks = []
        for idx, item in enumerate(retrieved_items, start=1):
            context_blocks.append(
                f"[Reference {idx} | score={item['score']}]\n"
                f"Q: {item['question']}\n"
                f"A: {item['answer']}"
            )
        context_text = "\n\n".join(context_blocks)
        user_content = (
            f"Use the following course dataset references if they help answer the student's question:\n\n"
            f"{context_text}\n\n"
            f"Student question: {user_query}"
        )
    else:
        user_content = user_query

    messages.append({"role": "user", "content": user_content})
    return messages
