email = "   Chris.Dev123@gmail.com   "

cleaned_email = email.strip().lower()

at_position = cleaned_email.find("@")
username_before_at = cleaned_email[:at_position]
domain = cleaned_email[at_position + 1:]
number_of_dots = cleaned_email.count(".")
ends_with_dot_com = cleaned_email.endswith(".com")

print(f"Cleaned Email: {cleaned_email}")
print(f"Position of @: {at_position}")
print(f"Username: {username_before_at}")
print(f"Domain: {domain}")
print(f"Number of dots: {number_of_dots}")
print(f"Ends with .com: {ends_with_dot_com}")


