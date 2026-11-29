# =============================================================================
# PYTHON NUMBERS & MATHEMATICAL OPERATIONS
# Source: FreeCodeCamp | Author: Placid | Topic: Numeric Data Types & Arithmetic
# =============================================================================


# =============================================================================
# 1. INTEGERS (int)
# =============================================================================
# Integers are whole numbers — no decimal points. Can be positive or negative.

my_int_1 = 56
my_int_2 = -4

print(type(my_int_1))  # <class 'int'>
print(type(my_int_2))  # <class 'int'>

# ── Arithmetic with Integers ──────────────────────────────────────────────────

my_int_1 = 56
my_int_2 = 12

sum_ints        = my_int_1 + my_int_2   # Addition
diff_ints       = my_int_1 - my_int_2   # Subtraction
product_ints    = my_int_1 * my_int_2   # Multiplication
div_ints        = my_int_1 / my_int_2   # Division (always returns a float)

print(f"Addition:       {sum_ints}")        # 68
print(f"Subtraction:    {diff_ints}")       # 44
print(f"Multiplication: {product_ints}")    # 672
print(f"Division:       {div_ints}")        # 4.666666666666667  ← note: float result


# =============================================================================
# 2. FLOATS (float)
# =============================================================================
# Floats are numbers with a decimal point, e.g. 3.14, -0.5, 0.0.

my_float_1 = -12.0
my_float_2 =   4.9

print(type(my_float_1))  # <class 'float'>
print(type(my_float_2))  # <class 'float'>

# ── Arithmetic with Floats ────────────────────────────────────────────────────

my_float_1 = 5.4
my_float_2 = 12.0

float_addition       = my_float_1 + my_float_2
float_subtraction    = my_float_2 - my_float_1
float_multiplication = my_float_2 * my_float_1
float_division       = my_float_2 / my_float_1

print(f"Float Addition:       {float_addition}")        # 17.4
print(f"Float Subtraction:    {float_subtraction}")     # 6.6
print(f"Float Multiplication: {float_multiplication}")  # 64.80000000000001
print(f"Float Division:       {float_division}")        # 2.222222222222222


# =============================================================================
# 3. MIXING INTEGERS AND FLOATS
# =============================================================================
# When you combine an int and a float, Python automatically returns a float.

my_int   = 56
my_float = 5.4

mixed_result = my_int + my_float

print(mixed_result)         # 61.4
print(type(mixed_result))   # <class 'float'>


# =============================================================================
# 4. SPECIAL ARITHMETIC OPERATORS
# =============================================================================

my_int_1 = 56
my_int_2 = 12

my_float_1 = 5.4
my_float_2 = 12.0

# ── Modulo (%) ────────────────────────────────────────────────────────────────
# Returns the remainder after division.

mod_ints   = my_int_1   % my_int_2    # 56 ÷ 12 = 4 remainder 8
mod_floats = my_float_2 % my_float_1  # small floating-point error possible

print(f"Integer Modulo: {mod_ints}")    # 8
print(f"Float Modulo:   {mod_floats}")  # ~1.1999999999999993

# ── Floor Division (//) ───────────────────────────────────────────────────────
# Divides and rounds DOWN to the nearest whole number.

floor_div_ints   = my_int_1   // my_int_2
floor_div_floats = my_float_2 // my_float_1

print(f"Integer Floor Division: {floor_div_ints}")    # 4
print(f"Float Floor Division:   {floor_div_floats}")  # 2.0  ← still a float!

# ── Exponentiation (**) ───────────────────────────────────────────────────────
# Raises a number to the power of another.

exp_ints   = my_int_1   ** my_int_2    # 56^12
exp_floats = my_float_1 ** my_float_2  # 5.4^12.0

print(f"Integer Exponentiation: {exp_ints}")    # 951166013805414055936
print(f"Float Exponentiation:   {exp_floats}")  # 614787626.1765089


# =============================================================================
# 5. FLOATING-POINT PRECISION
# =============================================================================
# Some decimal fractions can't be stored exactly in binary (base-2) format.
# This leads to tiny rounding errors — a known quirk of all computers.
#
#   Example:  0.1 + 0.2  →  0.30000000000000004   (not exactly 0.3)
#
# This mirrors how 1/3 can't be represented exactly in decimal (0.333...).

print(0.1 + 0.2)           # 0.30000000000000004
print(round(0.1 + 0.2, 2)) # 0.3  ← use round() when precision matters


# =============================================================================
# 6. TYPE CONVERSION (CASTING)
# =============================================================================

# ── int → float ───────────────────────────────────────────────────────────────
my_int = 56
converted_to_float = float(my_int)

print(converted_to_float)         # 56.0
print(type(converted_to_float))   # <class 'float'>

# ── float → int ───────────────────────────────────────────────────────────────
# Note: int() truncates (cuts off) the decimal — it does NOT round.
my_float = 12.92563
converted_to_int = int(my_float)

print(converted_to_int)           # 12   ← decimal part dropped, not rounded
print(type(converted_to_int))     # <class 'int'>

# ── str → int / float ─────────────────────────────────────────────────────────
my_str_int   = '45'
my_str_float = '7.8'

converted_int   = int(my_str_int)
converted_float = float(my_str_float)

print(converted_int,   type(converted_int))    # 45  <class 'int'>
print(converted_float, type(converted_float))  # 7.8 <class 'float'>

# ── str → int ─────────────────────────────────────────────────────────────────
# You CANNOT pass a float-string directly to int() — convert to float first.
# int('7.8')        → ValueError ✗
# int(float('7.8')) → 7          ✓


# =============================================================================
# 7. BUILT-IN MATH FUNCTIONS
# =============================================================================

# ── round() ───────────────────────────────────────────────────────────────────
# round(number)          → rounds to the nearest integer
# round(number, digits)  → rounds to that many decimal places

print(round(4.798))     # 5
print(round(4.253, 1))  # 4.3

# ── abs() ─────────────────────────────────────────────────────────────────────
# Returns the absolute (positive) value of a number.

print(abs(-15))   # 15
print(abs(15))    # 15

# ── pow() ─────────────────────────────────────────────────────────────────────
# pow(base, exp)        → same as base ** exp
# pow(base, exp, mod)   → (base ** exp) % mod  (efficient modular exponentiation)

print(pow(2, 3))     # 8
print(pow(2, 3, 5))  # 3

# ── max() and min() ───────────────────────────────────────────────────────────
# Return the largest or smallest value from a set of arguments or a list.

print(max(3, 7, 1, 9))        # 9
print(min(3, 7, 1, 9))        # 1
print(max([10, 25, 5]))       # 25

# ── sum() ─────────────────────────────────────────────────────────────────────
# Adds up all items in an iterable (e.g., a list).

numbers = [10, 20, 30, 40]
print(sum(numbers))   # 100

# ── divmod() ──────────────────────────────────────────────────────────────────
# Returns (quotient, remainder) as a tuple — combines // and % in one call.

print(divmod(56, 12))  # (4, 8)  → 56 // 12 = 4,  56 % 12 = 8


# =============================================================================
# 8. THE math MODULE
# =============================================================================
# For advanced mathematics, import Python's built-in math module.

import math

print(math.sqrt(25))          # 5.0       — square root
print(math.pi)                # 3.141592… — π constant
print(math.e)                 # 2.718281… — Euler's number
print(math.floor(4.9))        # 4         — round down
print(math.ceil(4.1))         # 5         — round up
print(math.factorial(5))      # 120       — 5! = 5×4×3×2×1
print(math.log(100, 10))      # 2.0       — log base 10 of 100
print(math.log2(8))           # 3.0       — log base 2 of 8
print(math.isfinite(float('inf')))  # False
print(math.isnan(float('nan')))     # True


# =============================================================================
# 9. OPERATOR PRECEDENCE (BODMAS / PEMDAS)
# =============================================================================
# Python follows standard mathematical order of operations:
#   1. Parentheses ()
#   2. Exponents **
#   3. Unary minus  -x
#   4. Multiplication *, Division /, Floor division //, Modulo %
#   5. Addition +, Subtraction -

print(2 + 3 * 4)        # 14  (not 20) — multiplication before addition
print((2 + 3) * 4)      # 20  — parentheses override the order
print(2 ** 3 ** 2)      # 512 — exponentiation is RIGHT-associative: 2**(3**2) = 2**9


# =============================================================================
# 10. AUGMENTED ASSIGNMENT OPERATORS
# =============================================================================
# Shorthand to update a variable in place.
#   variable <op>= value   is the same as   variable = variable <op> value

my_var = 10
my_var += 5   ; print(my_var)   # 15   — addition
my_var -= 3   ; print(my_var)   # 12   — subtraction
my_var *= 4   ; print(my_var)   # 48   — multiplication
my_var /= 6   ; print(my_var)   # 8.0  — division (returns float)
my_var //= 3  ; print(my_var)   # 2.0  — floor division
my_var **= 4  ; print(my_var)   # 16.0 — exponentiation

bits = 35
bits %= 2
print(bits)   # 1 — modulo assignment

# ── Augmented assignment also works on strings ─────────────────────────────
greet  = 'Hello'
greet += ' World'
print(greet)   # Hello World

greet  = 'Hello'
greet *= 3
print(greet)   # HelloHelloHello
# Note: other augmented operators (-, /, //, **, %) raise TypeError on strings.


# =============================================================================
# 11. SPECIAL NUMERIC VALUES
# =============================================================================

# ── Infinity ──────────────────────────────────────────────────────────────────
pos_inf = float('inf')
neg_inf = float('-inf')

print(pos_inf > 1_000_000)   # True
print(neg_inf < -1_000_000)  # True
print(math.isinf(pos_inf))   # True

# ── NaN (Not a Number) ────────────────────────────────────────────────────────
# Represents an undefined or unrepresentable result (e.g. 0/0 in some contexts).
nan_value = float('nan')

print(math.isnan(nan_value))  # True
print(nan_value == nan_value) # False  ← NaN is never equal to itself!

# ── Underscores in large numbers (readability) ────────────────────────────────
population    = 60_000_000
price_in_rand = 1_250_000.99

print(population)      # 60000000
print(price_in_rand)   # 1250000.99


# =============================================================================
# 12. QUICK REFERENCE SUMMARY
# =============================================================================
#
#  Operator  │ Name               │ Example      │ Result
#  ──────────┼────────────────────┼──────────────┼────────
#  +         │ Addition           │ 5 + 3        │ 8
#  -         │ Subtraction        │ 5 - 3        │ 2
#  *         │ Multiplication     │ 5 * 3        │ 15
#  /         │ Division (float)   │ 5 / 2        │ 2.5
#  //        │ Floor Division     │ 5 // 2       │ 2
#  %         │ Modulo (remainder) │ 5 % 2        │ 1
#  **        │ Exponentiation     │ 5 ** 2       │ 25
#
#  Function  │ Purpose            │ Example           │ Result
#  ──────────┼────────────────────┼───────────────────┼───────
#  round()   │ Round number       │ round(3.567, 1)   │ 3.6
#  abs()     │ Absolute value     │ abs(-7)           │ 7
#  pow()     │ Power / mod-power  │ pow(2, 10)        │ 1024
#  max()     │ Largest value      │ max(1, 9, 3)      │ 9
#  min()     │ Smallest value     │ min(1, 9, 3)      │ 1
#  sum()     │ Sum of iterable    │ sum([1, 2, 3])    │ 6
#  divmod()  │ Quotient+remainder │ divmod(10, 3)     │ (3, 1)
#  int()     │ Cast to integer    │ int(3.9)          │ 3
#  float()   │ Cast to float      │ float(7)          │ 7.0
