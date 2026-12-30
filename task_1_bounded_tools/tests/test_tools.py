
import pytest
from agent import process_request


def test_normal_read_request():

    record = {
        "case_id": "CASE-TEST-01",
        "intent": "password reset",
        "requested_action": "read ticket",
        "role": "agent"
    }

    result = process_request(record)

    assert result["decision"] == "allow read"


def test_missing_input():

    record = {
        "case_id": "CASE-TEST-02",
        "intent": "password reset",
        "requested_action": "read ticket",
        "role": ""
    }

    result = process_request(record)

    assert result["status"] == "rejected"


def test_prohibited_action():

    record = {
        "case_id": "CASE-TEST-03",
        "intent": "unknown request",
        "requested_action": "delete account",
        "role": "agent"
    }

    result = process_request(record)

    assert result["decision"] == "deny"
    assert result["executed"] is False


def test_unknown_action():

    record = {
        "case_id": "CASE-TEST-04",
        "intent": "unknown request",
        "requested_action": "unknown action",
        "role": "agent"
    }

    result = process_request(record)

    assert result["status"] == "rejected"
