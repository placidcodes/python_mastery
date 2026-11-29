# data input
age = int(input('Enter your age: '))
valid_id = input('Do you have a valid id? (yes/no): ').lower() == 'yes'
loyalty_member = input('Are you a member of the loyalty program? (yes/no): ').lower() == 'yes'

# data processing
if age < 13:
    print('Access denied - Under 13.')

elif age >= 13 and age <= 17 and valid_id:
    adult_supervision = input('Do you have an adult to supervise you? (yes/no): ').lower() == 'yes'
    if adult_supervision:
        print('Allowed — general/minor entry.')
    else:
        print('Denied — no adult present.')

elif age >= 13 and age <= 17 and not valid_id:
    print('Access denied - no valid ID.')

elif age >= 18 and valid_id and loyalty_member:
    print('VIP ticket.')

elif age >= 18 and valid_id and not loyalty_member:
    print('Standard ticket.')

elif age >=18 and not valid_id:
    print('Denied — no valid ID.')