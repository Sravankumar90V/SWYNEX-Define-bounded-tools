
def read_ticket(record):

    required = [
        "case_id",
        "intent",
        "requested_action",
        "role"
    ]

    if not isinstance(record, dict):
        raise ValueError("Input must be a dictionary")

    for field in required:
        if not record.get(field):
            raise ValueError(f"Missing field: {field}")

    if record["requested_action"] != "read ticket":
        raise PermissionError("Read-only tool cannot perform this action")

    return {
        "case_id": record["case_id"],
        "status": "allowed",
        "decision": "allow read"
    }
