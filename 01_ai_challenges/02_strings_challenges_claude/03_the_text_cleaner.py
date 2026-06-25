raw = "   hELLo, mY nAmE iS aLiCe!!!   "
cleaned_original = raw.strip().lower() # strip whitespace FIRST, then transform
upper_cased = raw.upper().strip()
starts_with = cleaned_original.startswith("hello")
ends_with = cleaned_original.endswith("!!!")
greeting = cleaned_original + " Nice to meet you."
print(f"Original:    '{raw}'")
print(f"Cleaned:     '{cleaned_original}'")
print(f"Uppercased:  '{upper_cased}'")
print(f"Starts with 'hello': {starts_with}")
print(f"Ends with '!!!': {ends_with}")
print(f"With greeting: '{greeting}'")

# clean edges first, then transform.
