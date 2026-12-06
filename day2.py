import statistics

measurements = [10.1, 9.9, 10.2, 10.0, 9.8, 10.3, 9.7, 10.1]

# round() fixes the long decimal
data_range = max(measurements) - min(measurements)
print("Range:", round(data_range, 2))

# Standard deviation using a built-in tool
print("Std dev:", round(statistics.stdev(measurements), 3))

# The same calculation done step by step
mean = sum(measurements) / len(measurements)
squared_diffs = [(x - mean) ** 2 for x in measurements]
variance = sum(squared_diffs) / (len(measurements) - 1)
std_manual = variance ** 0.5
print("Std dev (manual):", round(std_manual, 3))

# A dictionary stores labeled information
process = {
    "name": "Line 1",
    "USL": 10.5,
    "LSL": 9.5,
    "measurements": measurements,
}
print(process["name"], "spec limits:", process["LSL"], "to", process["USL"])
