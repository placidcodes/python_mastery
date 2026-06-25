product_price = float(input("Enter a price: "))
quantity = int(input("Enter quantity: "))
subtotal = product_price * quantity
vat = subtotal * 0.15
final_total = subtotal + vat

print(f"Subtotal: {subtotal:.2f}")
print(f"VAT: {vat:.2f}")
print(f"Final Total: {final_total:.2f}")