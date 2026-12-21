userInput = input("Enter a string: ")
result = {}

for i in range(len(userInput)):
    char = userInput[i]

    if char in "aeiouAEIOU":
        if char not in result:
            result[char] = []

        result[char].append(i)

print(result)