print("Hello, quality engineering!")

# Measurements from a process
measurements = [10.1, 9.9, 10.2, 10.0, 9.8]

total = sum(measurements)
count = len(measurements)
mean = total / count

print("Count:", count)
print("Mean:", mean)
print("Max:", max(measurements))
print("Min:", min(measurements))
print("Range:", max(measurements) - min(measurements))
