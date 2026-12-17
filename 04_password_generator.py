# Password Generator
import secrets
import string

length = int(input("Password length (minimum 8): "))
if length < 8:
    print("Please choose at least 8 characters.")
else:
    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(secrets.choice(characters) for _ in range(length))
    print("Generated password:", password)
