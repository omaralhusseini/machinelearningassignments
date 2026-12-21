#store problem
totalPrice =float( input("TotaL price: "))

MemberQ = input("Are you a member?: ")



if totalPrice < 50:
    finalPrice = totalPrice
elif 50 <= totalPrice <= 100:
    finalPrice= totalPrice * .9
elif 100 < totalPrice:
    finalPrice = totalPrice * .8


if MemberQ.lower() == "yes":
    finalPrice = finalPrice *.95



print(f"Final Total: {finalPrice}")

