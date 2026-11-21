"""Streamlit user interface for the CS-Assist chatbot."""

import streamlit as st


st.set_page_config(
    page_title="CS-Assist",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        :root {
            --cs-ink: #162033;
            --cs-muted: #5d6879;
            --cs-accent: #0f766e;
            --cs-accent-soft: #e8f5f2;
            --cs-border: #dbe4e8;
        }

        .stApp {
            background:
                linear-gradient(180deg, #f6fbfa 0, #ffffff 19rem);
        }

        [data-testid="stMainBlockContainer"] {
            max-width: 820px;
            padding-top: 2.5rem;
        }

        .cs-kicker {
            color: var(--cs-accent);
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            margin-bottom: 0.35rem;
            text-transform: uppercase;
        }

        .cs-title {
            color: var(--cs-ink);
            font-size: clamp(2rem, 5vw, 3.15rem);
            letter-spacing: -0.04em;
            line-height: 1.05;
            margin: 0;
        }

        .cs-subtitle {
            color: var(--cs-muted);
            font-size: 1rem;
            line-height: 1.65;
            margin: 0.8rem 0 1.8rem;
            max-width: 42rem;
        }

        .cs-status {
            align-items: center;
            background: var(--cs-accent-soft);
            border: 1px solid #b9ded7;
            border-radius: 0.75rem;
            color: #145c55;
            display: flex;
            font-size: 0.9rem;
            gap: 0.55rem;
            margin-bottom: 1.25rem;
            padding: 0.75rem 0.9rem;
        }

        .cs-status-dot {
            background: var(--cs-accent);
            border-radius: 999px;
            display: inline-block;
            height: 0.55rem;
            width: 0.55rem;
        }

        [data-testid="stChatMessage"] {
            border: 1px solid var(--cs-border);
            border-radius: 0.9rem;
            padding: 0.3rem 0.65rem;
        }

        [data-testid="stSidebar"] {
            border-right: 1px solid var(--cs-border);
        }

        [data-testid="stSidebar"] h2 {
            color: var(--cs-ink);
            letter-spacing: -0.02em;
        }

        [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
            color: #4b5563;
        }

        @media (max-width: 640px) {
            [data-testid="stMainBlockContainer"] {
                padding-top: 1.5rem;
            }

            .cs-subtitle {
                margin-bottom: 1.2rem;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.title("CS-Assist")
    st.caption("Academic support for CS undergraduates")
    st.divider()
    st.markdown("## Prototype status")
    st.markdown("**Interface:** Ready")
    st.markdown("**Dataset retrieval:** Not connected")
    st.markdown("**Gemini responses:** Not connected")
    st.divider()
    st.caption("This first build focuses only on the chat interface.")
    if st.button("Clear conversation", use_container_width=True):
        st.session_state.pop("messages", None)
        st.rerun()

st.markdown('<p class="cs-kicker">CSC649 Group Project</p>', unsafe_allow_html=True)
st.markdown('<h1 class="cs-title">Learn CS with clearer guidance.</h1>', unsafe_allow_html=True)
st.markdown(
    """
    <p class="cs-subtitle">
        Ask about programming concepts, algorithms, databases, Git, or common
        lab problems. CS-Assist will use a curated undergraduate knowledge base.
    </p>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    """
    <div class="cs-status">
        <span class="cs-status-dot"></span>
        UI prototype active — AI answers will be connected in a later build.
    </div>
    """,
    unsafe_allow_html=True,
)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hi! I’m CS-Assist. The chat interface is ready, but the "
                "knowledge dataset and Gemini response service are not connected yet."
            ),
        }
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a computer science question"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    prototype_notice = (
        "Your question was added to the conversation. Response generation is "
        "outside this UI-only build and will be connected next."
    )
    st.session_state.messages.append(
        {"role": "assistant", "content": prototype_notice}
    )
    with st.chat_message("assistant"):
        st.info(prototype_notice)
