# data input
zar_amount = 3225
exchange_rate = 0.052

# arithmetic
converted_amount = zar_amount * exchange_rate
rounded_amount = round(converted_amount, 2)
rounding_difference = abs(converted_amount - rounded_amount)

# output
print(f"ZAR amount: R{zar_amount:.2f}")
print(f"Exchange rate: {exchange_rate}")
print(f"Converted amount: {converted_amount}")
print(f"Rounded amount: {rounded_amount}")
print(f"Rounding difference: {rounding_difference}")

