age = 25
price = 99.99
is_member = True
score = 1000

str_age = str(age)
age_type = type(str_age)
str_age_len = len(str_age)

str_price = str(price)
price_type = type(str_price)
str_price_len = len(str_price)

str_is_member = str(is_member)
is_member_type = type(str_is_member)
str_is_member_length = len(str_is_member)

str_score = str(score)
score_type = type(str_score)
str_score_len = len(str_score)

is_age_numeric = str_age.isnumeric()
is_member_numeric = str_is_member.isnumeric()

print(f'age:        \'{str_age}\'\t-> type: {age_type} length: {str_age_len}')
print(f'price:      \'{str_price}\'\t-> type: {price_type} length: {str_price_len}')
print(f'is_member:  \'{str_is_member}\'\t-> type: {is_member_type} length: {str_is_member_length}')
print(f'score:      \'{str_score}\'\t-> type: {score_type} length: {str_score_len}')
print()
print(f'Combined: "I am {age} years old. My score is {score}!"')
print(f'Is \'{age}\' numeric: {is_age_numeric}')
print(f'Is \'{is_member}\' numeric: {is_member_numeric}')

