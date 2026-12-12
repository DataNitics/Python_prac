def build_valid_payload(registrations):
    """Filter rows with a valid email and return a payload of name and topic."""
    valid_rows = [row for row in registrations if row.get("email")]
    return [
        {"name": row["name"], "topic": row["topic"]}
        for row in valid_rows
    ]
