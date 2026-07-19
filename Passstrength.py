passwords = [
    "hello",
    "Hello123",
    "H3ll0@World",
    "12345678",
    "MyP@ss!"
]
special = "!@#$%^&*"
for password in passwords:
    print(f"\nChecking password: {password}")
    missing = []
    if len(password) < 8:
        missing.append("At least 8 characters")

    if not any(char.isupper() for char in password):
        missing.append("One uppercase letter")

    if not any(char.islower() for char in password):
        missing.append("One lowercase letter")

    if not any(char.isdigit() for char in password):
        missing.append("One digit")

    if not any(char in special for char in password):
        missing.append("One special character")

    if len(missing) == 0:
        print("Strong password")
    else:
        print("Weak password")
        print("Missing:")
        for item in missing:
            print("-", item)