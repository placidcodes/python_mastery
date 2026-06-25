username = "   DevChris123   "

cleaned_name = username.strip().lower()

contains_dev = "dev" in cleaned_name
contains_123 = "123" in cleaned_name


first3_chars = cleaned_name[:3]
last3_char = cleaned_name[-3:]

print(f"Cleaned Username: {cleaned_name}")
print(f"Contains 'dev': {contains_dev}")
print(f"Contains '123': {contains_123}")
print(f"First 3 chars: {first3_chars}")
print(f"Last 3 chars: {last3_char}")