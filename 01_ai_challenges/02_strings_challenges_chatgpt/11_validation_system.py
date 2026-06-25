username = " John123 "

cleaned_username = username.strip().lower()

spaces_in_username = " " not in cleaned_username # True

cleaned_username_len = len(cleaned_username)

contains_atleast_5_char = cleaned_username_len >= 5 

starts_with_letter = cleaned_username[0].isalpha() 

if spaces_in_username and contains_atleast_5_char and starts_with_letter:
    print("Valid username")
else:
    print("Invalid username")








