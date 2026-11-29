# data input
price_per_item = 120
quantity = 5
discount_rate = 0.20
delivery_fee = 79.50

# arithmetic
subtotal = price_per_item * quantity
discount_amount = subtotal * discount_rate
after_discount = subtotal - discount_amount
final_amount = after_discount + delivery_fee

print(f"Subtotal: R{subtotal:.2f}")
print(f"After discount: R{after_discount:.2f}")
print(f"Final amount: R{final_amount:.2f}")

