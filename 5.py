students = {
    "Sam": [95,90,92],
    "Ali": [80,85,88],
    "Ben": [98,94,96]
}

for name in students:
    scores = students[name]
    averages = sum(scores) / 3

    if averages > 90:
        print(name, "Honor Roll")
