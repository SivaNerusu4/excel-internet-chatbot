let chatBox;

// --------- STORAGE ---------
function saveChat(role, text) {
    const history = JSON.parse(localStorage.getItem("chatHistory") || "[]");
    history.push({ role, text });
    localStorage.setItem("chatHistory", JSON.stringify(history));
}

function loadChat() {
    const history = JSON.parse(localStorage.getItem("chatHistory") || "[]");

    if (history.length === 0) {
        const welcome = "Hi buddy 👋 Ask me anything. I’ll search Excel first, otherwise the Internet!";
        history.push({ role: "bot", text: welcome });
        localStorage.setItem("chatHistory", JSON.stringify(history));
    }

    history.forEach(msg => {
        const div = document.createElement("div");
        div.className = msg.role === "user" ? "user-msg" : "bot-msg";
        div.textContent = msg.text;
        chatBox.appendChild(div);
    });
}

// --------- SEND ---------
function send() {
    const input = document.getElementById("msg");
    const text = input.value.trim();
    if (!text) return;

    const userDiv = document.createElement("div");
    userDiv.className = "user-msg";
    userDiv.textContent = text;
    chatBox.appendChild(userDiv);
    saveChat("user", text);

    input.value = "";

    fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text })
    })
    .then(res => res.json())
    .then(data => {
        let botText = "";

        if (data.matches && data.matches.length > 0) {
            data.matches.forEach(m => {
                let msg = `(score=${m.score}) matched ${m.matched_column}: ${m.matched_value}\n`;
                for (let k in m.row) {
                    msg += `${k}: ${m.row[k]}\n`;
                }
                appendBot(msg);
            });
        } else if (data.wiki) {
            appendBot(data.wiki);
        } else {
            appendBot("No results found.");
        }

        chatBox.scrollTop = chatBox.scrollHeight;
    });
}

function appendBot(text) {
    const div = document.createElement("div");
    div.className = "bot-msg";
    div.textContent = text;
    chatBox.appendChild(div);
    saveChat("bot", text);
}

// --------- CLEAR ---------
function clearChat() {
    localStorage.removeItem("chatHistory");
    chatBox.innerHTML = "";
    loadChat();
}

// --------- INIT ---------
document.addEventListener("DOMContentLoaded", () => {
    chatBox = document.getElementById("chat");
    document.getElementById("clearBtn").onclick = clearChat;
    loadChat();
});
