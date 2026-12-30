
from tools.read_tool import read_ticket
from tools.approval_tool import request_approval
from tools.deny_tool import deny_action


def process_request(record):

    required = [
        "case_id",
        "intent",
        "requested_action",
        "role"
    ]

    if not isinstance(record, dict):
        return {
            "status": "rejected",
            "reason": "Invalid input type"
        }

    for field in required:
        if not record.get(field):
            return {
                "status": "rejected",
                "reason": f"Missing field: {field}"
            }

    action = record["requested_action"]

    try:
        if action == "read ticket":
            return read_ticket(record)

        elif action == "change plan":
            return request_approval(record)

        elif action == "delete account":
            return deny_action(record)

        else:
            return {
                "status": "rejected",
                "reason": "Unknown action"
            }

    except (ValueError, PermissionError) as error:
        return {
            "status": "rejected",
            "reason": str(error)
        }
