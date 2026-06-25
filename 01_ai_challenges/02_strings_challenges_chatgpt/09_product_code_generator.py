product_name = "wireless mouse"
brand = "logitech"
year = 2026

product_name = product_name.upper()



parts = product_name.split()

w_init = parts[0][0]
m_init = parts[1][0]

first3_brand_char = brand[:3].upper()
str_year = str(year)

print(f"Product Code: {w_init}{m_init}-{first3_brand_char}-{str_year}")