list1 = input("Enter First List: ").split(",")
list2 = input("Enter Second List: ").split(",")

list1 = [name.strip() for name in list1]
list2 = [name.strip() for name in list2]

commonNames = []

for name in list1:
    if name in list2:
        commonNames.append(name)

print("Common:", commonNames)