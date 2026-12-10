from flask import Flask, render_template, request, jsonify, session
import pandas as pd

from hybrid_nlu import parse_hybrid
from service import execute
from dialogue import enrich_with_context, update_state

app = Flask(__name__)

# Secret key for Flask sessions
app.secret_key = "birthday-assistant-development-key"

# Load Excel dataset
df = pd.read_excel("data/people.xlsx")

# Convert DOB into datetime format
df["DOB"] = pd.to_datetime(df["DOB"])

app.logger.warning("Birthday dataset loaded successfully!")
app.logger.warning("Total people: %s", len(df))


# Home page
@app.route("/")
def index():
    return render_template("index.html")


# Chat endpoint
@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({
            "answer": "Please enter a question."
        }), 400

    # Step 1: Understand the user's message
    parsed = parse_hybrid(message, df)

    # Step 2: Retrieve previous conversation state
    state = session.get("dialogue_state", {})

    # Step 3: Apply conversation context
    parsed = enrich_with_context(parsed, state, message)

    # Step 4: Generate response
    answer = execute(parsed, df)

    # Step 5: Update conversation memory
    state = update_state(parsed, state)

    # Step 6: Save session
    session["dialogue_state"] = state
    session.modified = True

    # Step 7: Debug information
    print("\n========== V5 DEBUG INFO ==========")
    print("USER MESSAGE:", message)
    print("DETECTED INTENT:", parsed["intent"])
    print("EXTRACTED ENTITIES:", parsed["entities"])
    print("DIALOGUE STATE:", state)
    print("CHATBOT RESPONSE:", answer)
    print("===================================\n")

    # Step 8: Return response
    return jsonify({
        "answer": answer,
        "debug": parsed,
        "dialogue_state": state
    })


# Reset conversation
@app.route("/reset", methods=["POST"])
def reset():

    session.pop("dialogue_state", None)

    return jsonify({
        "answer": "Conversation memory has been cleared."
    })


# Run V5 application
if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5004,
        debug=True
    )