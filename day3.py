import statistics


def calc_cp_cpk(data, lsl, usl):
    """Return Cp and Cpk for a list of measurements."""
    mean = statistics.mean(data)
    std = statistics.stdev(data)
    cp = (usl - lsl) / (6 * std)
    cpu = (usl - mean) / (3 * std)
    cpl = (mean - lsl) / (3 * std)
    cpk = min(cpu, cpl)
    return cp, cpk


def rate_process(cpk):
    if cpk >= 1.67:
        return "Excellent"
    elif cpk >= 1.33:
        return "Capable"
    elif cpk >= 1.0:
        return "Marginal"
    else:
        return "Not capable"


# Three processes, each with its own spec limits
processes = [
    {"name": "Line 1", "LSL": 9.5, "USL": 10.5,
     "data": [10.1, 9.9, 10.2, 10.0, 9.8, 10.3, 9.7, 10.1]},
    {"name": "Line 2", "LSL": 9.5, "USL": 10.5,
     "data": [10.0, 10.02, 9.98, 10.01, 9.99, 10.0, 10.03, 9.97]},
    {"name": "Line 3", "LSL": 9.5, "USL": 10.5,
     "data": [10.3, 10.35, 10.4, 10.3, 10.38, 10.32, 10.36, 10.34]},
]

# Loop through each process and print a result
for p in processes:
    cp, cpk = calc_cp_cpk(p["data"], p["LSL"], p["USL"])
    print(p["name"], "| Cp:", round(cp, 2), "| Cpk:", round(cpk, 2), "|", rate_process(cpk))