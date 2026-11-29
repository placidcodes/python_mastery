# data input
price_per_product = 229.99
products_sold = 17
expense_rate = 0.15
fixed_cost = 120

# arithmetic
total_revenue = price_per_product * products_sold
percentage_expense_amount = total_revenue * expense_rate
revenue_after_percentage_expense = total_revenue - percentage_expense_amount
final_amount_after_fixed_cost = revenue_after_percentage_expense - fixed_cost
remaining_revenue_percentage = round((final_amount_after_fixed_cost / total_revenue) * 100, 2)

# output
print(f"Total revenue: R{total_revenue:.2f}")
print(f"Percentage-based expense: R{percentage_expense_amount:.2f}")
print(f"Revenue after percentage expense: R{revenue_after_percentage_expense:.2f}")
print(f"Final amount after fixed cost: R{final_amount_after_fixed_cost:.2f}")
print(f"Percentage of revenue remaining: {remaining_revenue_percentage}%")