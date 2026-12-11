import glob
import json
import re

PATTERN = re.compile(
    r"FINAL:\s*cp\s*=\s*([\d.]+)\s*,\s*cpk\s*=\s*([\d.]+)\s*,\s*capable\s*=\s*(yes|no)",
    re.IGNORECASE,
)


def close(a, b, tol=0.02):
    """True if a is within 2% of b."""
    return abs(a - b) <= tol * abs(b)


rows = []
for path in sorted(glob.glob("tasks/spc_*.json")):
    task = json.load(open(path))
    ref = task["reference"]
    answer = json.load(open(f"results/{task['id']}.json"))["answer"]

    matches = PATTERN.findall(answer)
    if not matches:
        rows.append((task["id"], "NO FINAL LINE", False, False, False))
        continue

    cp, cpk, capable = matches[-1]
    cp_ok = close(float(cp), ref["cp"])
    cpk_ok = close(float(cpk), ref["cpk"])
    cap_ok = (capable.lower() == "yes") == ref["capable"]
    rows.append((task["id"], f"cp={cp} cpk={cpk} capable={capable}", cp_ok, cpk_ok, cap_ok))

print(f"{'task':8} {'Cp':>3} {'Cpk':>4} {'Verdict':>8}  claude said")
for tid, said, cp_ok, cpk_ok, cap_ok in rows:
    print(f"{tid:8} {'ok' if cp_ok else 'X':>3} {'ok' if cpk_ok else 'X':>4} {'ok' if cap_ok else 'X':>8}  {said}")

all_ok = sum(1 for r in rows if r[2] and r[3] and r[4])
print(f"\nFully correct: {all_ok}/{len(rows)}")
print(f"Cp correct: {sum(r[2] for r in rows)}/{len(rows)}")
print(f"Cpk correct: {sum(r[3] for r in rows)}/{len(rows)}")
print(f"Capable verdict correct: {sum(r[4] for r in rows)}/{len(rows)}")

json.dump(
    [{"id": r[0], "cp_ok": r[2], "cpk_ok": r[3], "verdict_ok": r[4]} for r in rows],
    open("scores_numeric.json", "w"),
    indent=2,
)