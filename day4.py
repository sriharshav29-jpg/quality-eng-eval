import json
import pandas as pd

# 1. Build a small table and save it as a CSV file
df = pd.DataFrame({
    "line": ["Line 1"] * 4 + ["Line 2"] * 4,
    "value": [10.1, 9.9, 10.2, 10.0, 10.0, 10.02, 9.98, 10.01],
})
df.to_csv("measurements.csv", index=False)

# 2. Read it back from the file
data = pd.read_csv("measurements.csv")
print(data)

# 3. Summarize each line
summary = data.groupby("line")["value"].agg(["mean", "std", "min", "max"])
print(summary.round(3))

# 4. Save a benchmark task as a JSON file
task = {
    "id": "spc_001",
    "category": "SPC and capability",
    "difficulty": "easy",
    "prompt": (
        "A process has LSL 9.5 and USL 10.5. The measurements are "
        "10.1, 9.9, 10.2, 10.0, 9.8, 10.3, 9.7, 10.1. "
        "Calculate Cp and Cpk and say whether the process is capable."
    ),
    "reference_answer": {"cp": 0.82, "cpk": 0.80},
    "rubric": [
        "Calculates Cp close to 0.82",
        "Calculates Cpk close to 0.80",
        "Concludes the process is not capable (Cpk below 1.33)",
    ],
}

with open("task_001.json", "w") as f:
    json.dump(task, f, indent=2)

# 5. Read the JSON back
with open("task_001.json") as f:
    loaded = json.load(f)
print(loaded["prompt"])
