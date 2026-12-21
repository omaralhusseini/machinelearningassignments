number = input("Enter a number: ")

while len(number) > 1:
    total = 0

    for digit in number:
        total = total + int(digit)

    number = str(total)

print("Digital Root is: ", number)