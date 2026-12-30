
def deny_action(record):

    if not isinstance(record, dict):
        raise ValueError("Input must be a dictionary")

    if not record.get("case_id"):
        raise ValueError("Missing case_id")

    if record.get("requested_action") != "delete account":
        raise PermissionError("Unsupported deny action")

    return {
        "case_id": record["case_id"],
        "status": "denied",
        "decision": "deny",
        "executed": False
    }
