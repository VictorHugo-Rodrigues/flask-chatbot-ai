// Tema escuro/claro
const toggleBtn = document.getElementById("toggle-dark");
toggleBtn.addEventListener("click", () => {
  document.body.classList.toggle("dark");
  toggleBtn.textContent = document.body.classList.contains("dark") ? "☀️" : "🌙";
});

document.addEventListener("DOMContentLoaded", () => {
  const chatForm = document.getElementById("chat-form");
  const textarea = document.getElementById("mensagem");
  const chatContainer = document.getElementById("chat-container");
  const btnEnviar = document.getElementById("enviar");

  const appendMessage = (tipo, texto) => {
    const aviso = chatContainer.querySelector(".no-history");
    if (aviso) aviso.remove();

    const wrap = document.createElement("div");
    wrap.classList.add("message", tipo);
    wrap.innerHTML = `<span>${tipo === "user" ? "Você" : "IA"}</span><p>${texto}</p>`;
    chatContainer.appendChild(wrap);
    chatContainer.scrollTop = chatContainer.scrollHeight;
  };

  const appendTyping = () => {
    const typing = document.createElement("div");
    typing.classList.add("message", "bot", "typing");
    typing.innerHTML = `<span>IA</span><p>Digitando...</p>`;
    chatContainer.appendChild(typing);
    chatContainer.scrollTop = chatContainer.scrollHeight;
    return typing;
  };

  const enviarMensagem = async () => {
    const mensagem = textarea.value.trim();
    if (!mensagem) return;

    appendMessage("user", mensagem);
    textarea.value = "";
    textarea.focus();

    const typingEl = appendTyping();

    btnEnviar.disabled = true;

    try {
      const res = await fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ mensagem })
      });

      typingEl.remove();

      if (!res.ok) {
        const err = await res.json().catch(() => ({}));
        appendMessage("bot", err?.erro || "Erro ao contatar o servidor.");
        return;
      }

      const data = await res.json();
      appendMessage("bot", data.resposta);
    } catch (e) {
      typingEl.remove();
      appendMessage("bot", "Erro de rede. Tente novamente.");
      console.error(e);
    } finally {
      btnEnviar.disabled = false;
    }
  };

  chatForm.addEventListener("submit", (e) => {
    e.preventDefault();
    enviarMensagem();
  });

  textarea.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      enviarMensagem();
    }
  });
});
