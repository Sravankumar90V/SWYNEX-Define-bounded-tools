
def request_approval(record):

    if not isinstance(record, dict):
        raise ValueError("Input must be a dictionary")

    if not record.get("case_id"):
        raise ValueError("Missing case_id")

    if record.get("requested_action") != "change plan":
        raise PermissionError("Unsupported approval action")

    return {
        "case_id": record["case_id"],
        "status": "approval_required",
        "decision": "require approval",
        "executed": False
    }
