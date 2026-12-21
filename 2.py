password = input("Enter Password")
upperChar = any(char.issuper() for char in password)
specialChar = any(not char.isalnum() and not char.isspace()
                  for char in password) 
    


if 8 <= len(password) <=16 and upperChar and specialChar:
    print("valid!")
else:
    print("invalid!")
    