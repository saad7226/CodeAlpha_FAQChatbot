const form = document.querySelector("#chatForm");
const input = document.querySelector("#chatInput");
const messages = document.querySelector("#messages");
const sendButton = document.querySelector("#sendButton");
const charCount = document.querySelector("#charCount");

function escapeHtml(value) {
  const element = document.createElement("div");
  element.textContent = value;
  return element.innerHTML;
}

function scrollToLatest() {
  messages.scrollTop = messages.scrollHeight;
}

function appendUserMessage(text) {
  const row = document.createElement("div");
  row.className = "message-row user-row";
  row.innerHTML = `<div class="message user-message"></div>`;
  row.querySelector(".message").textContent = text;
  messages.appendChild(row);
  scrollToLatest();
}

function appendBotMessage(answer, data = {}) {
  const row = document.createElement("div");
  row.className = "message-row bot-row";
  const note = data.matched_question && !data.fallback
    ? `<span class="match-note">Closest match: ${escapeHtml(data.matched_question)} · ${Math.round(data.confidence * 100)}% confidence</span>`
    : "";

  row.innerHTML = `
    <div class="bot-avatar">H</div>
    <div class="message bot-message">
      <p>${escapeHtml(answer)}</p>
      ${note}
    </div>`;
  messages.appendChild(row);
  scrollToLatest();
}

function showTyping() {
  const row = document.createElement("div");
  row.id = "typingIndicator";
  row.className = "message-row bot-row";
  row.innerHTML = `
    <div class="bot-avatar">H</div>
    <div class="message bot-message typing"><span></span><span></span><span></span></div>`;
  messages.appendChild(row);
  scrollToLatest();
}

function removeTyping() {
  document.querySelector("#typingIndicator")?.remove();
}

async function sendQuestion(question) {
  const text = question.trim();
  if (!text) {
    input.focus();
    return;
  }

  appendUserMessage(text);
  input.value = "";
  charCount.textContent = "0/500";
  sendButton.disabled = true;
  showTyping();

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text })
    });
    const data = await response.json();
    removeTyping();

    if (!response.ok) {
      appendBotMessage(data.error || "Something went wrong. Please try again.");
      return;
    }
    appendBotMessage(data.answer, data);
  } catch (error) {
    removeTyping();
    appendBotMessage("I could not connect to the assistant. Please check the server and try again.");
  } finally {
    sendButton.disabled = false;
    input.focus();
  }
}

form.addEventListener("submit", event => {
  
  event.preventDefault();
  sendQuestion(input.value);
});

input.addEventListener("input", () => {
  charCount.textContent = `${input.value.length}/500`;
});

input.addEventListener("keydown", event => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    sendQuestion(input.value);
  }
});

document.querySelectorAll("[data-question]").forEach(button => {
  button.addEventListener("click", () => sendQuestion(button.dataset.question));
});

document.querySelector("#clearChat").addEventListener("click", () => {
  messages.innerHTML = `
    <div class="message-row bot-row">
      <div class="bot-avatar">H</div>
      <div class="message bot-message">
        <p>Hello! I’m your CodeAlpha FAQ assistant.</p>
        <p>Ask me about tasks, submissions, certificates, or the internship process.</p>
      </div>
    </div>`;
  input.focus();
});
