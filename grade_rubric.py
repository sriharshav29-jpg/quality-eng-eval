import glob
import json
import os
import re

import anthropic

client = anthropic.Anthropic()
os.makedirs("grades", exist_ok=True)

GRADER_MODEL = "claude-sonnet-5-5"

for path in sorted(glob.glob("tasks/*.json")):
    task = json.load(open(path))
    if task["type"] != "rubric":
        continue

    out_path = f"grades/{task['id']}.json"
    if os.path.exists(out_path):
        print("Skipping (already graded):", task["id"])
        continue

    answer = json.load(open(f"results/{task['id']}.json"))["answer"]
    rubric_text = "\n".join(f"{i + 1}. {r}" for i, r in enumerate(task["rubric"]))
    n = len(task["rubric"])

    prompt = f"""You are grading an answer against a rubric. Be strict and literal: a rubric point passes only if the answer clearly satisfies it.

TASK:
{task['prompt']}

ANSWER TO GRADE:
{answer}

RUBRIC:
{rubric_text}

Reply with ONLY a JSON object and no other text, in this format:
{{"grades": [{{"point": 1, "pass": true, "reason": "one short sentence"}}]}}
Include exactly {n} entries, one per rubric point."""

    try:
        reply = client.messages.create(
            model=GRADER_MODEL,
            max_tokens=1500,
            messages=[{"role": "user", "content": prompt}],
        )
        text = "".join(b.text for b in reply.content if b.type == "text")
    except Exception as e:
        print("ERROR on", task["id"], "-", e)
        continue

    match = re.search(r"\{.*\}", text, re.DOTALL)
    try:
        grades = json.loads(match.group())["grades"]
    except Exception:
        print("Could not parse grader output for", task["id"], "- saving raw text")
        grades = None

    with open(out_path, "w") as f:
        json.dump({"id": task["id"], "grades": grades, "raw": text}, f, indent=2)
    print("Graded:", task["id"])

# Summary
print("\nTask        Points passed")
total_pass = total_points = 0
for path in sorted(glob.glob("grades/*.json")):
    g = json.load(open(path))
    if not g["grades"]:
        print(f"{g['id']:11} (could not parse)")
        continue
    passed = sum(1 for x in g["grades"] if x["pass"])
    total_pass += passed
    total_points += len(g["grades"])
    print(f"{g['id']:11} {passed}/{len(g['grades'])}")
print(f"\nOverall rubric points passed: {total_pass}/{total_points}")