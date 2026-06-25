name = "bobby"
sur_name = "larson"
name_length = len(name) + len(sur_name)
print(f"{'Full name:':<15} {name.capitalize()} {sur_name.capitalize()}")
print(f"{'Name length:':<15} {name_length}")
print(f"{'Shouted:':<15} {name.upper()} {sur_name.upper()}")

# The :<15 means: left-align the label in a field 15 chars wide