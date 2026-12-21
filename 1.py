userInput = input()
numlist = []
letterList = []

i=0
while i < len(userInput):
    if userInput[i].isalpha():
        letterList.append(userInput[i])
    elif userInput[i].isdigit():
        numlist.append(int(userInput[i]))
    i+=1


word = "".join(letterList)
total = sum(numlist) 

print(word)
print(total)