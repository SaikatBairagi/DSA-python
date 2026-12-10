scores = [78, 95, 67, 88, 95, 72, 95, 84]

print(f"Highest Score {max(scores)}")
print(f"Min Score {min(scores)}")
print(f"Total score {sum(scores)}")
print(f"Count of 95 appears {scores.count(95)}")
print(f"Index of first 88 {scores.index(88)}")
scores.sort()
print(f"Sorted result {scores}")
