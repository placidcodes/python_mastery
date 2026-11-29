# data input
starting_reading = 4500
ending_reading = 4875
cost_per_unit = 1.80
number_of_days = 25
service_fee = 75

# arithmetic
units_used = ending_reading - starting_reading
usage_cost = cost_per_unit * units_used
final_bill = service_fee + usage_cost
average_daily_usage = units_used / number_of_days
percentage_of_bill = round((usage_cost / final_bill) * 100, 2)

# output
print(f"Units used: {units_used}")
print(f"Usage cost: R{usage_cost:.2f}")
print(f"Final bill: R{final_bill:.2f}")
print(f"Average daily usage: {average_daily_usage:.2f}")
print(f"Percentage of bill from usage: {percentage_of_bill}%")