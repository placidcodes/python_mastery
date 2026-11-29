ticket_class = input('Business or Economy class?: ').lower().strip()
available_classes = ('business','economy')
bag_weight = float(input('Enter bag weight: '))
bag_length = float(input('Enter bag length: '))
bag_width = float(input('Enter bag width: '))
bag_height = float(input('Enter bag height: '))
has_power_bank = input('Does your bag contain a power bank (yes/no)?: ').lower().strip() == 'yes'
problem_count = 0

# input validation
if ticket_class not in available_classes:
    print('Error: Invalid class.')

elif bag_weight <= 0:
    print('Error: Invalid weight (weight is zero or negative).')

elif bag_length <= 0 or bag_width <= 0 or bag_height <= 0:
    print('Error: One (or more) of the three bag dimensions is zero or negative.')

else:
    # limits
    size_limit = 158

    # bag overweight checks for economy and business class
    if ticket_class == 'economy': # and 23kg weight limit
        weight_limit = 23

    else: # business class (the only other valid value): 32 kg limit
        weight_limit = 32

    # bag measurements
    total_size = bag_length + bag_width + bag_height

    # problem checks
    if bag_weight > weight_limit:
        problem_count += 1
        print(f'Your bag is {round(bag_weight - weight_limit, 1)} kg overweight.')

    # bag dimensions check
    if total_size > size_limit:
        problem_count += 1
        print(f'Your bag dimensions exceed the limit by {round(total_size - size_limit, 1)} cm.')

    # prohibited item check (power bank check)
    if has_power_bank:
        problem_count += 1
        print('Prohibited item: A power bank is not allowed in a checked bag.')

    # final verdict
    if problem_count == 0:
        print('Bag accepted.')

    elif has_power_bank:
        print('Bag rejected.')

    else:
        print(f'Action needed: fix {problem_count} issue(s) before check-in.')