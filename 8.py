numbers = [1,1,2,3,3,3,4]

result = []
checked = []

for num in numbers:
    if num not in numbers:
        frequency = numbers.count(num)
        result.append((num, frequency))
        checked.append(num)

print(result)