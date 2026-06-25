password = "PyThOn123!"

password_len = len(password)
contains_123 = "123" in password

uppercase_count = 0
lowercase_count = 0
for char in password:
    if char.isupper():
        uppercase_count += 1
    elif char.islower():
        lowercase_count += 1

reversed_password = password[::-1]

print(f"Password: {password}")
print(f"Length: {password_len}")
print(f"Contains '123': {contains_123}")
print(f"Uppercase letters: {uppercase_count}")
print(f"Lowercase letters: {lowercase_count}")
print(f"Reversed: {reversed_password}")

