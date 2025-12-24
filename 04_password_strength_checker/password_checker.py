password = input("Enter your password: ")

length_ok = len(password) >= 8
has_digit = any(char.isdigit() for char in password)
has_upper = any(char.isupper() for char in password)
has_lower = any(char.islower() for char in password)

if length_ok and has_digit and has_upper and has_lower:
    print("Strong password 💪")
else:
    print("Weak password ❌")
