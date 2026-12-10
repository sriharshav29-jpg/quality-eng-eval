import glob
import json
import re

for path in sorted(glob.glob("tasks/spc_*.json")):
    task = json.load(open(path))
    p = task["prompt"]

    lsl, usl = map(float, re.search(r"LSL = (\d+\.?\d*) and USL = (\d+\.?\d*)", p).groups())
    data = json.loads(re.search(r"\[.*?\]", p).group())

    m = sum(data) / len(data)
    s = (sum((x - m) ** 2 for x in data) / (len(data) - 1)) ** 0.5
    cp = (usl - lsl) / (6 * s)
    cpk = min(usl - m, m - lsl) / (3 * s)

    ok = (abs(cp - task["reference"]["cp"]) < 0.002
          and abs(cpk - task["reference"]["cpk"]) < 0.002)
    print(task["id"], "OK" if ok else "MISMATCH")