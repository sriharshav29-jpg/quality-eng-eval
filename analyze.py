import glob
import json

import pandas as pd

rows = []

# Numeric tasks: 3 checks each (Cp, Cpk, capable verdict)
numeric = {r["id"]: r for r in json.load(open("scores_numeric.json"))}
for path in sorted(glob.glob("tasks/*.json")):
    t = json.load(open(path))
    if t["type"] == "numeric":
        s = numeric[t["id"]]
        passed = int(s["cp_ok"]) + int(s["cpk_ok"]) + int(s["verdict_ok"])
        rows.append({"category": t["category"], "task": t["id"], "passed": passed, "total": 3})
    else:
        g = json.load(open(f"grades/{t['id']}.json"))["grades"]
        rows.append({
            "category": t["category"], "task": t["id"],
            "passed": sum(1 for x in g if x["pass"]), "total": len(g),
        })

df = pd.DataFrame(rows)
summary = df.groupby("category").agg(
    tasks=("task", "count"), passed=("passed", "sum"), total=("total", "sum")
)
summary["pct"] = (100 * summary["passed"] / summary["total"]).round(0).astype(int)
print(summary)

overall_p, overall_t = df["passed"].sum(), df["total"].sum()
print(f"\nOverall: {overall_p}/{overall_t} = {100 * overall_p / overall_t:.0f}%")

print("\nTasks with any missed point:")
for _, r in df[df["passed"] < df["total"]].iterrows():
    print(f"  {r['task']}: {r['passed']}/{r['total']}")

lines = ["| Category | Tasks | Points passed | % |", "|---|---|---|---|"]
for cat, r in summary.iterrows():
    lines.append(f"| {cat} | {r['tasks']} | {r['passed']}/{r['total']} | {r['pct']}% |")
lines.append(f"| **Overall** | {len(df)} | {overall_p}/{overall_t} | {100 * overall_p / overall_t:.0f}% |")
open("results_table.md", "w").write("\n".join(lines))
print("\nSaved results_table.md")