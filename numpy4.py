h_rate = np.array([
    [75, 76, 79],
    [74, 84, 90],
    [73, 82, 78]
])

print("Average heart rate:", h_rate.mean(axis=0))

print("Highest reading:", h_rate.max(axis=0))

print("Readings above 80:", h_rate[h_rate > 80])