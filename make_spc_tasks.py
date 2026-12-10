import json
import os
import random
import statistics

random.seed(42)  # same tasks every time you run it
os.makedirs("tasks", exist_ok=True)

# Five different spec limit pairs, reused across the 10 tasks
specs = [(9.5, 10.5), (49.0, 51.0), (4.9, 5.1), (99.0, 101.0), (19.5, 20.5)]

for i in range(1, 11):
    lsl, usl = specs[(i - 1) % 5]
    mid = (lsl + usl) / 2
    width = usl - lsl

    # Random process: sometimes centered, sometimes shifted
    mean = mid + random.uniform(-0.25, 0.25) * width
    sd = width * random.uniform(0.05, 0.22)
    data = [round(random.gauss(mean, sd), 3) for _ in range(10)]

    # Reference answers calculated from the data
    m = statistics.mean(data)
    s = statistics.stdev(data)
    cp = (usl - lsl) / (6 * s)
    cpk = min(usl - m, m - lsl) / (3 * s)

    task = {
        "id": f"spc_{i:02d}",
        "category": "SPC and capability",
        "type": "numeric",
        "prompt": (
            f"A process has LSL = {lsl} and USL = {usl}. "
            f"Ten measurements: {data}. "
            "Calculate Cp and Cpk using the sample standard deviation (n-1). "
            "Then say whether the process is capable (Cpk >= 1.33)."
        ),
        "reference": {
            "cp": round(cp, 3),
            "cpk": round(cpk, 3),
            "capable": cpk >= 1.33,
        },
    }

    with open(f"tasks/spc_{i:02d}.json", "w") as f:
        json.dump(task, f, indent=2)

    print(task["id"], "| Cp:", round(cp, 2), "| Cpk:", round(cpk, 2), "| capable:", cpk >= 1.33)

print("Done. Check the tasks folder.")
