guest_name = input('Please enter your name: ').strip()
room_type = input('Select a room type (standard, deluxe, or suite): ').lower().strip()
available_room_types = ('standard', 'deluxe', 'suite')
num_of_guests = int(input('Select number of guests: '))
num_of_nights = int(input('Enter the number of nights: '))
travelling_pets = input('Are you travelling with any pets? (yes/no): ').lower().strip() == 'yes'

# input validation
if len(guest_name) < 2:
    print('Error: Guest name cannot be shorter than 2 characters.')

elif room_type not in available_room_types:
    print('Error: Invalid room type. Please choose from standard, deluxe, or suite.')

elif num_of_guests < 1:
    print('Error: Number of guests is less than 1.')

elif not (1 <= num_of_nights <= 30):
    print('Error: Number of nights is outside 1 to 30.')

else:
    # room details
    if room_type == 'standard':
        rate_per_night = 900
        max_guests = 2

    elif room_type == 'deluxe':
        rate_per_night = 1500
        max_guests = 3

    else: # room type = suite (the only other valid option)
        rate_per_night = 2800
        max_guests = 5

    # booking problems
    issue_count = 0

    if num_of_guests > max_guests:
        issue_count += 1
        print(f'{room_type.capitalize()} rooms accommodate a maximum of {max_guests} guests. {num_of_guests - max_guests} guest(s) over the limit.')

    if travelling_pets and room_type == 'standard':
        issue_count += 1
        print('Pets are not allowed in standard rooms.')

    if issue_count > 0:
        print(f'Booking cannot be confirmed: blocked by {issue_count} issue(s).')

    else:
        # confirmation
        room_cost = rate_per_night * num_of_nights # no discount rate included
        loyalty_member = input('Are you a hotel loyalty member? (yes/no): ').lower().strip() == 'yes'
        add_breakfast = input('Add daily breakfast? (yes/no): ').lower().strip() == 'yes'
        breakfast_cost = 0
        discount_rate = 0.0

        print(f'Booking reference: {guest_name[0:3].upper()}-{room_type[0].upper()}-{num_of_nights}')
        print(f'{num_of_nights} nights ({num_of_nights // 7} week(s) and {num_of_nights % 7} day(s)).')

        # discount rate options
        if loyalty_member:
            discount_rate += 0.10

        if num_of_nights >= 7:
            discount_rate += 0.05

        discounted_price = room_cost - (room_cost * discount_rate)

        # total
        if add_breakfast:
            breakfast_cost += 120 * num_of_nights * num_of_guests
            total = breakfast_cost + discounted_price

        else:
            total = discounted_price

        print(f'Total: R{round(total, 2)}')