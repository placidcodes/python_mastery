password = "Hello@World123"
password_length = len(password)
all_uppercase = password.isupper()
all_lowercase = password.islower()
has_at_symbol = "@" in password
no_spaces = " " not in password
at_symbol_count = password.count("@")
print(f"Password:       '{password}'")
print(f"Length:         {password_length}")
print(f"All uppercase:  {all_uppercase}")
print(f"All lowercase:  {all_lowercase}")
print(f"Has '@' symbol: {has_at_symbol}")
print(f"No spaces:      {no_spaces}")
print(f"'@' count:      {at_symbol_count}")





