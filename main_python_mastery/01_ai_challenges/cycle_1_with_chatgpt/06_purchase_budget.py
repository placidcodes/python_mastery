# data input
available_money = float(input("Enter amount: R"))
item_price = 245.99
quantity = int(input("Enter quantity: "))
additional_fee = 89.99

# arithmetic
item_cost = item_price * quantity
money_after_items = available_money - item_cost
money_after_additional_fee = money_after_items - additional_fee
total_cost = item_cost + additional_fee
percentage_of_money_spent = round(total_cost / available_money * 100, 2)

# output
print(f"Item cost: R{item_cost:.2f}")
print(f"Money remaining after items: R{money_after_items:.2f}")
print(f"Money remaining after fee: R{money_after_additional_fee:.2f}")
print(f"Percentage of money spent: {percentage_of_money_spent}%")
