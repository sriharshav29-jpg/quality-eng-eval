import glob
import json
import random

random.seed(7)
tasks = []
for p in sorted(glob.glob("tasks/*.json")):
    t = json.load(open(p))
    if t["type"] == "rubric":
        tasks.append(t)

sample = random.sample(tasks, 15)
sample.sort(key=lambda t: t["id"])

lines = ["# Human review sheet", "Judge each rubric point yourself. The AI grades are hidden on purpose."]
for t in sample:
    answer = json.load(open(f"results/{t['id']}.json"))["answer"]
    lines.append(f"\n---\n\n## {t['id']}\n")
    lines.append(f"**Prompt:** {t['prompt']}\n")
    lines.append("**Rubric:**")
    for i, r in enumerate(t["rubric"], 1):
        lines.append(f"{i}. {r}")
    lines.append("\n**Claude's answer:**\n")
    lines.append(answer)

open("review_sheet.md", "w").write("\n".join(lines))
json.dump([t["id"] for t in sample], open("review_ids.json", "w"))
print("Wrote review_sheet.md with", len(sample), "tasks")