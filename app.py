from flask import Flask, render_template, request, jsonify, session
import pandas as pd
import logging

from hybrid_nlu import parse_hybrid
from service import execute
from dialogue import enrich_with_context, update_state

# Flask application
app = Flask(__name__)

app.secret_key = "birthday-assistant-development-key"

# Logging configuration
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load birthday dataset
df = pd.read_excel("data/people.xlsx")
df["DOB"] = pd.to_datetime(df["DOB"])

logger.info("Birthday dataset loaded successfully!")
logger.info("Total people: %s", len(df))


# Homepage
@app.route("/")
def index():
    return render_template("index.html")


# Chat API
@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()

        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({
                "response": "Please enter a message."
            }), 400

        # Initialize conversation state
        if "conversation_state" not in session:
            session["conversation_state"] = {}

        # Parse user intent
        parsed = parse_hybrid(user_message, df)

        # Add conversation context
        parsed = enrich_with_context(
            parsed,
            session["conversation_state"]
        )

        # Execute the requested action
        response = execute(parsed, df)

        # Update conversation state
        session["conversation_state"] = update_state(
            parsed,
            session["conversation_state"]
        )

        return jsonify({
            "response": response
        })

    except Exception as e:
        logger.exception("Chat processing error")

        return jsonify({
            "response": "Sorry, something went wrong. Please try again."
        }), 500


# Health check endpoint
@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Birthday Assistant"
    }), 200


# Run application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5004,
        debug=False
    )