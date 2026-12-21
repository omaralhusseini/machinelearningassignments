n = int(input("Enter Number: "))

fact = 1 
total = 0

for i in range(1,n+1):
    fact = fact * i

print("factorial is", fact)
print("sum is", total)

if fact % total == 0:
    print("Is divisible")
else:
    print("Is Not Divisible")