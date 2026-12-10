from datetime import date, timedelta


# 1. Format birthday results
def format_rows(rows):

    if rows.empty:
        return "No matching birthdays found in the database."

    return "\n".join(
        f"{r.Name} - {r.DOB.strftime('%d %B')} ({r.Relationship})"
        for _, r in rows.iterrows()
    )


# 2. Execute the user's request
def execute(parsed, df):

    intent = parsed["intent"]
    e = parsed["entities"]

    work = df.copy()
    today = date.today()

    # 3. Handle unknown person names FIRST
    if "unknown_person_name" in e:

        name = e["unknown_person_name"]

        return (
            f"Sorry, I couldn't find {name} in the birthday "
            "dataset. Please check the name and try again."
        )

    # 4. Search for a specific known person
    if "person_id" in e:

        matches = df[
            df["Person_ID"].astype(str)
            == str(e["person_id"])
        ]

        if matches.empty:
            return (
                "Sorry, I couldn't find that person "
                "in the birthday database."
            )

        r = matches.iloc[0]

        if intent == "person_place":
            return f"{r.Name} stays in {r.Place_of_Stay}."

        return (
            f"{r.Name}'s birthday is "
            f"{r.DOB.strftime('%d %B %Y')}."
        )

    # 5. Handle location queries without a name
    if intent == "person_place":
        return "Please provide the person's full name."

    # 6. Filter by relationship
    if "relationship" in e:

        work = work[
            work["Relationship"].fillna("").str.lower()
            == str(e["relationship"]).lower()
        ]

    # 7. Filter by tomorrow's date
    if e.get("relative_date") == "tomorrow":

        target = today + timedelta(days=1)

        work = work[
            (work["DOB"].dt.month == target.month)
            & (work["DOB"].dt.day == target.day)
        ]

    # 8. Filter by month
    month = e.get("month")

    if e.get("relative_month") == "next":

        month = 1 if today.month == 12 else today.month + 1

    if month:

        work = work[
            work["DOB"].dt.month == int(month)
        ]

    # 9. Handle ambiguous relationship queries
    if (
        "relationship" in e
        and not month
        and e.get("relative_date") != "tomorrow"
        and intent == "birthday_search"
        and len(work) > 1
    ):

        names = ", ".join(work["Name"].tolist())

        return (
            f"I found multiple {e['relationship'].lower()}s: "
            f"{names}. Whose birthday would you like to know? "
            "Please enter their name."
        )

    # 10. Count birthdays
    if intent == "count_birthdays":

        return f"I found {len(work)} matching birthdays."

    # 11. Find upcoming birthdays within 30 days
    if intent == "upcoming_birthdays":

        def days(row):

            candidate = date(
                today.year,
                row.DOB.month,
                row.DOB.day
            )

            if candidate < today:

                candidate = date(
                    today.year + 1,
                    row.DOB.month,
                    row.DOB.day
                )

            return (candidate - today).days

        work = work.assign(
            _days=work.apply(days, axis=1)
        )

        work = work[
            (work["_days"] >= 0)
            & (work["_days"] <= 30)
        ].sort_values("_days")

    # 12. Return formatted results
    return format_rows(work)