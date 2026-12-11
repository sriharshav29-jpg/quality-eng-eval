import glob
import json
import os
import sys

import anthropic

client = anthropic.Anthropic()
os.makedirs("results", exist_ok=True)

MODEL = "claude-sonnet-5-5"

# Optional: run only the tasks you name, e.g. python3 run_eval.py spc_01 msa_01
wanted = sys.argv[1:]

paths = sorted(glob.glob("tasks/*.json"))
if wanted:
    paths = [p for p in paths if os.path.basename(p)[:-5] in wanted]

for path in paths:
    task = json.load(open(path))
    out_path = f"results/{task['id']}.json"

    # Skip tasks that already have an answer, so reruns don't cost money
    if os.path.exists(out_path):
        print("Skipping (already done):", task["id"])
        continue

    prompt = task["prompt"]
    if task["type"] == "numeric":
        prompt += (
            "\n\nEnd your answer with one final line in exactly this format: "
            "FINAL: cp=<number>, cpk=<number>, capable=<yes or no>"
        )

    try:
        reply = client.messages.create(
            model=MODEL,
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}],
        )
        answer = "".join(b.text for b in reply.content if b.type == "text")
    except Exception as e:
        print("ERROR on", task["id"], "-", e)
        continue

    with open(out_path, "w") as f:
        json.dump({"id": task["id"], "model": MODEL, "answer": answer}, f, indent=2)
    print("Done:", task["id"])

print("Finished.")
