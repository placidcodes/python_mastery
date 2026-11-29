temperature = float(input('Enter temperature: '))
hour_of_day = int(input('Enter hour of day: '))
home_occupancy = input('Is anyone home? (yes/no): ').lower() == 'yes'
mode = input('Eco or Comfort Mode?: ').lower()
is_day = 6 <= hour_of_day <= 21

# user input validation 
if not (-10 <= temperature <= 50):
    print('Sensor error: Invalid temperature.')

elif not (0 <= hour_of_day <= 23):
    print('Error: Invalid hour.')

# elif 'eco' != mode != 'comfort':
elif mode not in ('eco', 'comfort'):
    print('Error: Mode is not Eco or Comfort.')

# safety override
elif temperature >= 35:
    print('Overheating alert, cooling on.')

elif temperature <= 5:
    print('Freeze-risk alert, heating on.')

# nobody home
elif not home_occupancy:

    if temperature < 12:
        print(f'Heating on (nobody home), {temperature} is below 12°C.')
        
    elif temperature > 30:
        print(f'Cooling on (nobody home), {temperature} is above 30°C.')

    else:
        print(f'Idle (nobody home), {temperature}°C is within the 12-30° range.')

# somebody home - rule 4
elif home_occupancy:

    if is_day and mode == 'comfort':
        low = 21
        high = 24

    elif mode == 'comfort': # night + comfort
        low = 18
        high = 20

    elif is_day: # eco + day
        low = 19
        high = 22

    else: # eco + night
        low = 16
        high = 18

    if temperature < low:
        print(f'Heating on. {temperature}°C is below minimum.')

    elif temperature > high:
        print(f'Cooling on. {temperature}°C is above maximum.')

    else:
        print(f'{temperature}°C is within range.')
