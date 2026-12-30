
# Agentic AI Internship - Task 01

## Project
Simulated Support Triage Agent

## Objective
Define bounded tools with read-only permissions
and approval boundaries.

## Technologies
- Python
- Pandas
- Pytest
- JSON
- CSV

## Tools Developed

1. read_ticket
   - Retrieves ticket information.
   - Read-only permission.

2. request_approval
   - Requests approval for subscription changes.
   - Does not execute changes.

3. deny_action
   - Rejects prohibited account deletion requests.

## Workflow

1. Load synthetic practice data.
2. Validate input fields.
3. Identify requested action.
4. Select the appropriate tool.
5. Return the decision.
6. Save results in output.csv.

## Testing

Validation covers:
- Normal input.
- Missing input.
- Prohibited action.
- Unknown action.

## Assumptions

- Only predefined actions are supported.
- Approval does not mean execution.
- The practice dataset is synthetic.
- Role is retained as input metadata.
- No real customer accounts are accessed.

## Limitations

- No production integration.
- No actual account modifications.
- No real human approval workflow.
- No external LLM integration.

## Execution

Install dependencies:

python -m pip install pandas pytest 

Run:

python process_data.py

Test:

python -m pytest -v
