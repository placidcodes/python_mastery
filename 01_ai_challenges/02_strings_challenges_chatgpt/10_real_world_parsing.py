data = " name: John Doe | email: john@example.com | age: 25 "

clean_data = data.strip().split("|")

name_field = clean_data[0].strip().split(":")
name_value = name_field[1].strip()

email_field = clean_data[1].strip().split(":")
email_value = email_field[1].strip()

age_field = clean_data[2].strip().split(":")
str_age = age_field[1].strip()
int_age = int(age_field[1].strip())

print(f"{{\"{name_field[0]}\": \"{name_value}\", \"{email_field[0]}\": \"{email_value}\", \"{age_field[0]}\": {int_age}}}")
