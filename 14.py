original = {"A":1,"B":2,"C":1}
result = {}

for key in original:
    value = original[key]

    if value not in result:
        result[value] = []

    result[value].append(key)

print(result)