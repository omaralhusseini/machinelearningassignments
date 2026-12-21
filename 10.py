store = {"apple": 0.5, "bread": 2.0, "milk": 1.5}

cart = []

action = input("Add, Remove, Or Done: ")

while action != "Done":
    item = input("Enter Item: ")

    if action == "Add":
        if item in store:
            cart.append(item)
        else:
            print("Error, item is not in store")

    elif action == "Remove":
        if item in cart:
            cart.remove(item)

    action = input("Add, Remove, Or Done: ")

total = 0

for item in cart:
    total = total + store[item]

print("Total Bill $" + str(total))