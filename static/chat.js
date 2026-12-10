javascript
// Send message to chatbot
async function sendMessage() {

    const input = document.getElementById("user-input");
    const chatBox = document.getElementById("chat-box");

    const message = input.value.trim();

    if (message === "") {
        return;
    }

    // Display user message
    const userDiv = document.createElement("div");
    userDiv.className = "user-message";
    userDiv.textContent = message;

    chatBox.appendChild(userDiv);

    input.value = "";

    try {

        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        if (!response.ok) {
            throw new Error("Server request failed.");
        }

        const data = await response.json();

        // Get chatbot response
        const botReply = data.response || data.answer || "Sorry, I couldn't find an answer.";

        // Display chatbot response
        const botDiv = document.createElement("div");
        botDiv.className = "bot-message";
        botDiv.textContent = botReply;

        chatBox.appendChild(botDiv);

        // Speak chatbot response
        speakResponse(botReply);

    } catch (error) {

        const errorDiv = document.createElement("div");
        errorDiv.className = "bot-message";
        errorDiv.textContent = "Sorry, something went wrong!";

        chatBox.appendChild(errorDiv);

        console.error("Chat error:", error);
    }

    chatBox.scrollTop = chatBox.scrollHeight;
}


// Voice input using speech recognition
function startListening() {

    const SpeechRecognition =
        window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
        alert("Speech recognition is not supported in this browser.");
        return;
    }

    const recognition = new SpeechRecognition();

    recognition.lang = "en-IN";
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;

    recognition.start();

    recognition.onresult = function (event) {

        const transcript = event.results[0][0].transcript;

        document.getElementById("user-input").value = transcript;

        sendMessage();
    };

    recognition.onerror = function (event) {
        console.error("Speech recognition error:", event.error);
    };
}


// Voice output using speech synthesis
function speakResponse(text) {

    if (!("speechSynthesis" in window)) {
        return;
    }

    window.speechSynthesis.cancel();

    const speech = new SpeechSynthesisUtterance(text);

    speech.lang = "en-IN";
    speech.rate = 1;
    speech.pitch = 1;

    window.speechSynthesis.speak(speech);
}


// Reset conversation
async function resetConversation() {

    const chatBox = document.getElementById("chat-box");

    try {

        const response = await fetch("/reset", {
            method: "POST"
        });

        if (!response.ok) {
            throw new Error("Unable to reset conversation.");
        }

        chatBox.innerHTML = "";

        const botDiv = document.createElement("div");
        botDiv.className = "bot-message";
        botDiv.textContent = "Hello! How can I help you with birthdays?";

        chatBox.appendChild(botDiv);

        window.speechSynthesis.cancel();

    } catch (error) {

        console.error("Reset error:", error);
        alert("Unable to reset conversation. Please try again.");

    }
}


// Send message when Enter key is pressed
document.addEventListener("DOMContentLoaded", function () {

    const input = document.getElementById("user-input");

    if (input) {

        input.addEventListener("keypress", function (event) {

            if (event.key === "Enter") {
                event.preventDefault();
                sendMessage();
            }

        });

    }

});