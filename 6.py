word1 = input("Enter first word: ")
word2 = input("Enter second word: ")

result = ""


for i in range(len(word1)):
    result = result + word1[i] + word2[i]


print(result)