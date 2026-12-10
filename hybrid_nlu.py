from nlu import parse as parse_rule_based
from llm_nlu import parse_with_llm


ALLOWED_INTENTS = {
    "birthday_search",
    "count_birthdays",
    "upcoming_birthdays",
    "person_place",
    "unknown"
}


def parse_hybrid(message, people):

    try:
        # Step 1: Ask the LLM to understand the message
        llm_result = parse_with_llm(message)

        # Step 2: Validate the response structure
        if not isinstance(llm_result, dict):
            raise ValueError("Invalid LLM response")

        intent = llm_result.get("intent")
        entities = llm_result.get("entities")

        if intent not in ALLOWED_INTENTS:
            raise ValueError("Invalid intent")

        if not isinstance(entities, dict):
            raise ValueError("Invalid entities")

        # Step 3: Prepare validated output
        result = {
            "intent": intent,
            "entities": {}
        }

        # Step 4: Validate month
        month = entities.get("month")

        if month is not None:
            month = int(month)

            if 1 <= month <= 12:
                result["entities"]["month"] = month

        # Step 5: Validate relative date
        if entities.get("relative_date") == "tomorrow":
            result["entities"]["relative_date"] = "tomorrow"

        if entities.get("relative_month") == "next":
            result["entities"]["relative_month"] = "next"

        # Step 6: Match relationship against Excel data
        relationship = entities.get("relationship")

        if relationship:
            matches = people[
                people["Relationship"].str.lower()
                == str(relationship).lower()
            ]

            if not matches.empty:
                result["entities"]["relationship"] = (
                    matches.iloc[0]["Relationship"]
                )

        # Step 7: Match person against Excel data
        person_name = entities.get("person_name")

        if person_name:
            person = people[
                people["Name"].str.lower()
                == str(person_name).strip().lower()
            ]

            # Check nickname if full name is not found
            if person.empty:
                person = people[
                    people["Nickname"].fillna("").str.lower()
                    == str(person_name).strip().lower()
                ]

            if not person.empty:
                row = person.iloc[0]

                result["entities"]["person_id"] = row["Person_ID"]
                result["entities"]["person_name"] = row["Name"]

        # Step 8: Use fallback if the LLM found no useful information
        if intent == "unknown" and not result["entities"]:
            raise ValueError("No useful information extracted")

        print("NLU MODE: LLM")

        return result

    except Exception as error:

        print("LLM unavailable or invalid:", error)
        print("NLU MODE: RULE-BASED FALLBACK")

        # Use existing V4 rule-based NLU
        return parse_rule_based(message, people)