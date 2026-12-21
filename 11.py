sentence = input("Enter a sentence:  ")


sentence = sentence.lower()
sentence = sentence.replace(" ", "")

if sentence == sentence[::-1]:
    print(True)
else:
    print(False)
    