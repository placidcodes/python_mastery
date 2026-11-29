# data input
trip_distance = 20
distance_per_tank = 6

# arithmetic
complete_tanks = trip_distance // distance_per_tank
remaining_distance = trip_distance % distance_per_tank
total_tanks_needed = (trip_distance + distance_per_tank - 1) // distance_per_tank 

# output
print(f"Complete tanks: {complete_tanks}")
print(f"Remaining distance: {remaining_distance} km")
print(f"Total tanks needed: {total_tanks_needed}")
