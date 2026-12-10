import calendar
import re

# Month names and their corresponding numbers
MONTHS = {
    month.lower(): number
    for number, month in enumerate(calendar.month_name)
    if month
}


def parse(message, people):

    text = message.lower().strip()

    result = {
        "intent": "unknown",
        "entities": {}
    }

    # 1. Intent classification
    if re.search(r"\b(how many|count|number of|total)\b", text):
        result["intent"] = "count_birthdays"

    elif re.search(r"\b(where|location|stay|live|lives)\b", text):
        result["intent"] = "person_place"

    elif re.search(
        r"\b(upcoming|next 30 days|coming birthdays)\b", text
    ):
        result["intent"] = "upcoming_birthdays"

    else:
        result["intent"] = "birthday_search"

    # 2. Extract relative date
    if re.search(r"\btomorrow\b", text):
        result["entities"]["relative_date"] = "tomorrow"

    # 3. Extract relative month
    if re.search(r"\bnext month\b", text):
        result["entities"]["relative_month"] = "next"

    # 4. Extract month
    for name, number in MONTHS.items():

        if re.search(r"\b" + re.escape(name) + r"\b", text):
            result["entities"]["month"] = number
            break

    # 5. Extract relationship
    relationships = people["Relationship"].dropna().unique()

    for relationship in sorted(relationships, key=len, reverse=True):

        token = str(relationship).lower()

        if re.search(
            r"\b" + re.escape(token) + r"(s)?\b",
            text
        ):
            result["entities"]["relationship"] = relationship
            break

    # 6. Extract complete person's name FIRST
    person_found = False

    sorted_people = people.copy()

    sorted_people["_name_length"] = (
        sorted_people["Name"].astype(str).str.len()
    )

    sorted_people = sorted_people.sort_values(
        "_name_length",
        ascending=False
    )

    for _, row in sorted_people.iterrows():

        candidate = str(row["Name"]).strip()

        if candidate and re.search(
            r"\b" + re.escape(candidate.lower()) + r"\b",
            text
        ):

            result["entities"]["person_id"] = row["Person_ID"]
            result["entities"]["person_name"] = row["Name"]

            person_found = True
            break

    # 7. Check nicknames if complete name was not found
    if not person_found:

        for _, row in people.iterrows():

            candidate = str(row.get("Nickname", "")).strip()

            if candidate and candidate.lower() != "nan":

                if re.search(
                    r"\b" + re.escape(candidate.lower()) + r"\b",
                    text
                ):

                    result["entities"]["person_id"] = row["Person_ID"]
                    result["entities"]["person_name"] = row["Name"]

                    person_found = True
                    break

    # 8. Extract unknown person's name from location queries
    if not person_found and result["intent"] == "person_place":

        patterns = [
            r"\bwhere does\s+(.+?)\s+(?:stay|live)\b",
            r"\bwhere is\s+(.+?)\s+(?:staying|living)\b"
        ]

        for pattern in patterns:

            match = re.search(pattern, text)

            if match:
                result["entities"]["unknown_person_name"] = (
                    match.group(1).strip().title()
                )
                break

    # 9. Extract unknown person's name from birthday queries
    if not person_found and result["intent"] == "birthday_search":

        patterns = [
            r"\bwhen is\s+(.+?)'s birthday\b",
            r"\bwhen is\s+(.+?) birthday\b",
            r"\bbirthday of\s+(.+?)[?.!]*$",
            r"\bwhat is\s+(.+?)'s birthday\b",
            r"\btell me\s+(.+?)'s birthday\b"
        ]

        for pattern in patterns:

            match = re.search(pattern, text)

            if match:

                unknown_name = match.group(1).strip()

                # Remove unnecessary words and punctuation
                unknown_name = re.sub(
                    r"^(?:the birthday of|about)\s+",
                    "",
                    unknown_name
                )

                unknown_name = unknown_name.strip(" .?!")

                if unknown_name:
                    result["entities"]["unknown_person_name"] = (
                        unknown_name.title()
                    )

                break

    return result