// ==========================================
// V5: Voice Input and Voice Output
// ==========================================

// Check browser speech recognition support
const SpeechRecognition =
    window.SpeechRecognition ||
    window.webkitSpeechRecognition;

let recognition = null;
let isListening = false;


// ==========================================
// 1. Initialize Speech Recognition
// ==========================================

if (SpeechRecognition) {

    recognition = new SpeechRecognition();

    recognition.lang = "en-IN";
    recognition.continuous = false;
    recognition.interimResults = false;

    recognition.onstart = function () {

        isListening = true;

        const micButton = document.getElementById("mic-button");

        if (micButton) {
            micButton.textContent = "🛑 Stop Listening";
        }
    };


    recognition.onresult = function (event) {

        const transcript =
            event.results[0][0].transcript;

        const input = document.getElementById("user-input");

        input.value = transcript;

        // Automatically send recognized speech
        sendMessage();
    };


    recognition.onerror = function (event) {

        console.error("Speech recognition error:", event.error);

        if (event.error === "not-allowed") {
            alert("Please allow microphone access.");
        } else if (event.error === "no-speech") {
            alert("No speech detected. Please try again.");
        } else {
            alert("Speech recognition error: " + event.error);
        }
    };


    recognition.onend = function () {

        isListening = false;

        const micButton = document.getElementById("mic-button");

        if (micButton) {
            micButton.textContent = "🎤 Speak";
        }
    };

}


// ==========================================
// 2. Start or Stop Voice Input
// ==========================================

function toggleVoiceInput() {

    if (!recognition) {

        alert(
            "Speech recognition is not supported in this browser. Please use Google Chrome."
        );

        return;
    }

    if (isListening) {

        recognition.stop();

    } else {

        try {
            recognition.start();
        } catch (error) {
            console.error(error);
        }

    }
}


// ==========================================
// 3. Text-to-Speech Output
// ==========================================

function speakResponse(message) {

    if (!("speechSynthesis" in window)) {
        console.log("Speech synthesis is not supported.");
        return;
    }

    // Stop previous speech
    window.speechSynthesis.cancel();

    const speech = new SpeechSynthesisUtterance(message);

    speech.lang = "en-IN";
    speech.rate = 1;
    speech.pitch = 1;
    speech.volume = 1;

    window.speechSynthesis.speak(speech);
}


// ==========================================
// 4. Send User Message to Chatbot
// ==========================================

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

        // Display chatbot response
        const botDiv = document.createElement("div");

        botDiv.className = "bot-message";
        botDiv.textContent = data.answer;

        chatBox.appendChild(botDiv);

        // Speak chatbot response
        speakResponse(data.answer);

    } catch (error) {

        const errorDiv = document.createElement("div");

        errorDiv.className = "bot-message";
        errorDiv.textContent = "Sorry, something went wrong!";

        chatBox.appendChild(errorDiv);

        console.error(error);
    }

    chatBox.scrollTop = chatBox.scrollHeight;
}


// ==========================================
// 5. Reset Conversation Memory
// ==========================================

async function resetConversation() {

    try {

        // Stop any ongoing voice recognition
        if (recognition && isListening) {
            recognition.stop();
        }

        // Stop speech output
        if ("speechSynthesis" in window) {
            window.speechSynthesis.cancel();
        }

        const response = await fetch("/reset", {

            method: "POST"

        });

        const data = await response.json();

        // Clear previous messages
        const chatBox = document.getElementById("chat-box");

        chatBox.innerHTML = "";

        // Display reset confirmation
        const botDiv = document.createElement("div");

        botDiv.className = "bot-message";
        botDiv.textContent = data.answer;

        chatBox.appendChild(botDiv);

    } catch (error) {

        console.error(error);

        alert("Unable to reset conversation.");
    }
}


// ==========================================
// 6. Send Message When Enter Is Pressed
// ==========================================

document.getElementById("user-input").addEventListener(
    "keypress",
    function (event) {

        if (event.key === "Enter") {

            sendMessage();

        }

    }
);