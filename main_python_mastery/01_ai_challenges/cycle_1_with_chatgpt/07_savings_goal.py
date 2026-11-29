# data input
starting_balance = float(input("Enter start balance: R"))
monthly_deposit = float(input("Enter monthly deposit amount: R"))
number_of_months = int(input("Enter number of months: "))

# arithmetic
total_monthly_contributions = monthly_deposit * number_of_months
final_savings_balance = total_monthly_contributions + starting_balance
percentage_monthly_contributions = round((total_monthly_contributions / final_savings_balance) * 100, 2)

# output
print(f"Total monthly contributions: R{total_monthly_contributions:.2f}")
print(f"Final savings balance: R{final_savings_balance:.2f}")
print(f"Percentage from monthly contributions: {percentage_monthly_contributions}%")
print(f"Starting balance remaining after contributions: R{starting_balance:.2f}")