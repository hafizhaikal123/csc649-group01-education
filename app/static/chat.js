const chatLog = document.getElementById("chat-log");
const chatForm = document.getElementById("chat-form");
const inputEl = document.getElementById("question-input");
const sendBtn = document.getElementById("send-btn");
const statusBadge = document.getElementById("status-badge");
const providerSelect = document.getElementById("provider-select");
const history = [];

function escapeHtml(str) {
  return str
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

function formatResponse(text) {
  const parts = text.split(/```(?:[a-zA-Z0-9_+-]+)?\n?/);
  return parts
    .map((part, idx) => {
      if (idx % 2 === 1) {
        return `<pre><code>${escapeHtml(part.trim())}</code></pre>`;
      }
      return escapeHtml(part);
    })
    .join("");
}

function addMessage(role, text, sources = []) {
  const wrapper = document.createElement("div");
  wrapper.className = `msg ${role === "user" ? "msg-user" : "msg-bot"}`;

  const bubble = document.createElement("div");
  bubble.className = "msg-bubble";
  if (role === "user") {
    bubble.textContent = text;
  } else {
    bubble.innerHTML = formatResponse(text);
  }
  wrapper.appendChild(bubble);

  if (role === "bot" && sources.length > 0) {
    const details = document.createElement("details");
    details.className = "sources-box";
    const summary = document.createElement("summary");
    summary.textContent = `Used ${sources.length} dataset reference(s)`;
    details.appendChild(summary);

    const list = document.createElement("ul");
    sources.forEach((src) => {
      const li = document.createElement("li");
      li.textContent = `${src.question} (score: ${src.score})`;
      list.appendChild(li);
    });
    details.appendChild(list);
    wrapper.appendChild(details);
  }

  chatLog.appendChild(wrapper);
  chatLog.scrollTop = chatLog.scrollHeight;
  return wrapper;
}

async function checkHealth() {
  try {
    const res = await fetch("/api/health");
    const data = await res.json();
    statusBadge.textContent = data.ok
      ? `Ollama Ready (${data.dataset_pairs} Q&A pairs)`
      : data.message;
    statusBadge.className = `badge ${data.ok ? "badge-ok" : "badge-err"}`;
  } catch (err) {
    statusBadge.textContent = "Server offline";
    statusBadge.className = "badge badge-err";
  }
}

async function sendQuestion(question) {
  addMessage("user", question);
  const thinkingEl = addMessage("bot", "Thinking...");
  sendBtn.disabled = true;

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question, history, provider: providerSelect.value }),
    });
    const data = await res.json();
    thinkingEl.remove();

    if (!res.ok) {
      addMessage("bot", data.error || "Something went wrong.");
    } else {
      addMessage("bot", data.answer, data.sources || []);
      history.push({ role: "user", content: question });
      history.push({ role: "assistant", content: data.answer });
    }
  } catch (err) {
    thinkingEl.remove();
    addMessage("bot", "Could not reach the Flask server.");
  } finally {
    sendBtn.disabled = false;
    inputEl.focus();
  }
}

chatForm.addEventListener("submit", (e) => {
  e.preventDefault();
  const q = inputEl.value.trim();
  if (!q) return;
  inputEl.value = "";
  sendQuestion(q);
});

inputEl.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    chatForm.requestSubmit();
  }
});

document.querySelectorAll(".chip").forEach((btn) => {
  btn.addEventListener("click", () => {
    inputEl.value = btn.dataset.q;
    chatForm.requestSubmit();
  });
});

checkHealth();
