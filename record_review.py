import json

ids = json.load(open("review_ids.json"))
human = {}
for tid in ids:
    task = json.load(open(f"tasks/{tid}.json"))
    n = len(task["rubric"])
    while True:
        s = input(f"{tid} ({n} points) - type p or f for each point, e.g. {'p' * n}: ").strip().lower()
        if len(s) == n and set(s) <= {"p", "f"}:
            human[tid] = [c == "p" for c in s]
            break
        print("Please type exactly", n, "letters, each p or f")
json.dump(human, open("human_grades.json", "w"), indent=2)

agree = total = 0
for tid, marks in human.items():
    ai = json.load(open(f"grades/{tid}.json"))["grades"]
    for h, a in zip(marks, ai):
        total += 1
        agree += h == a["pass"]
        if h != a["pass"]:
            print("DISAGREE:", tid, "point", a["point"], "| you:", "pass" if h else "fail",
                  "| AI:", "pass" if a["pass"] else "fail", "-", a["reason"])
print(f"\nAgreement: {agree}/{total} = {100 * agree / total:.0f}%")