first_name = "Nyxara"
last_name = "Solara"
full_name = f"{first_name} {last_name}"
name_length = len(full_name)
full_name_all_caps = full_name.upper()
first_initial = full_name[0:1]
last_initial = full_name[len(first_name) + 1:len(first_name) + 2]

print(f"Full name: {full_name}")
print(f"Name length: {name_length}")
print(f"Uppercase: {full_name_all_caps}")
print(f"Initials: {first_initial}.{last_initial}")


