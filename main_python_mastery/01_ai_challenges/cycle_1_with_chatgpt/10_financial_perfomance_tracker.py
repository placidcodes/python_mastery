# data input 
selling_price_per_product = 279
cost_per_product = 190
products_sold = 33
fixed_operating_expense = 250

# aritmetic 
total_revenue = selling_price_per_product * products_sold
total_product_cost = cost_per_product * products_sold
gross_profit = total_revenue - total_product_cost
final_profit = gross_profit - fixed_operating_expense
profit_margin = round((final_profit / total_revenue) * 100, 2)
product_cost_percentage = round(cost_per_product / selling_price_per_product * 100, 2)

# output
print(f"Total revenue: R{total_revenue:.2f}")
print(f"Total product cost: R{total_product_cost:.2f}")
print(f"Gross profit: R{gross_profit:.2f}")
print(f"Final profit: R{final_profit:.2f}")
print(f"Profit margin: {profit_margin}%")
print(f"Product cost percentage: {product_cost_percentage}%")