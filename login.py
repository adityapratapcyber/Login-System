print("== LOGIN SYSTEM ==")

username = input("Username: ")
password = input("Password: ")

if username == "admin" and password == "1234":
    print("\nLogin Successful")
    print("Welcome Admin")
elif username == "admin":
    print("\nIncorrect Password")
else:
    print("\nUser Not Found")

print("\nProgram Ended")
