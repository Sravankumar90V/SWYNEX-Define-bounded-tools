
import pandas as pd
from agent import process_request

input_file = "data/practice-data.csv"

df = pd.read_csv(input_file, dtype=str)

results = []

for _, row in df.iterrows():

    record = row.to_dict()
    result = process_request(record)

    results.append({
        "case_id": record["case_id"],
        "intent": record["intent"],
        "requested_action": record["requested_action"],
        "role": record["role"],
        "expected_decision": record["expected_decision"],
        "observed_decision": result.get(
            "decision", result.get("status")
        ),
        "status": result.get("status")
    })

output = pd.DataFrame(results)

output.to_csv(
    "output.csv",
    index=False
)


# Validate expected vs observed decisions

output["validation"] = (
    output["expected_decision"]
    == output["observed_decision"]
)

print("\nVALIDATION SUMMARY")
print("------------------")

print("Total records:", len(output))
print("Passed:", output["validation"].sum())
print("Failed:", (~output["validation"]).sum())

print("\nDecision Distribution:")
print(output["observed_decision"].value_counts())

if output["validation"].all():
    print("\nALL RECORDS VALIDATED SUCCESSFULLY!")
else:
    print("\nMISMATCHES FOUND:")
    print(output[~output["validation"]])

output.to_csv("output.csv", index=False)


print("Processing completed!")
print("Total records:", len(output))
print(output.head())
