import secrets
import string

length = int(input("Enter password length required: "))

characters = string.ascii_letters + string.digits + string.punctuation

passwords = ''.join(secrets.choice(characters) for _ in range(length))

print("Your password is:", passwords)
