user_code = input('Enter your access code: ').rstrip()

if len(user_code) < 8:
    print('Code must be at least 8 characters long.')
elif not ('0' in user_code or
          '1' in user_code or
          '2' in user_code or
          '3' in user_code or
          '4' in user_code or
          '5' in user_code or
          '6' in user_code or
          '7' in user_code or
          '8' in user_code or
          '9' in user_code):
     print('Code must contain at least one digit.')
elif user_code == user_code.lower():
      print('Code must contain at least one uppercase letter.')
elif 'password' in user_code.lower():
     print('Cannot contain the word "password" in your code.')
else:
     print('Access granted.')