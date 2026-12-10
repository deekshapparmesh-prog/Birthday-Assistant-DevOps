def enrich_with_context(parsed, state, message=""):
    """
    Reuse previous information only for follow-up questions.
    """

    entities = parsed["entities"]
    text = message.lower().strip()

    # Identify whether this is a follow-up question.
    follow_up_phrases = [
        "what about",
        "how about",
        "and in",
        "what if"
    ]

    is_follow_up = any(
        phrase in text for phrase in follow_up_phrases
    )

    if is_follow_up:

        if "month" not in entities and "relative_month" not in entities:
            if "month" in state:
                entities["month"] = state["month"]

        if "relationship" not in entities:
            if "relationship" in state:
                entities["relationship"] = state["relationship"]

    return parsed


def update_state(parsed, state, last_result_ids=None):
    """
    Save useful information from the current message.
    """

    entities = parsed["entities"]

    if "month" in entities:
        state["month"] = entities["month"]

    if "relationship" in entities:
        state["relationship"] = entities["relationship"]

    if last_result_ids is not None:
        state["last_result_ids"] = last_result_ids

    return state