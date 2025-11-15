"""
Operators — examples showing arithmetic, augmented assignment, comparison,
logical, bitwise, membership and identity operators with short comments.
"""

# Arithmetic operators
a = 10
b = 3

print(a + b)   # addition -> 13
print(a - b)   # subtraction -> 7
print(a * b)   # multiplication -> 30
print(a / b)   # true division -> 3.333...
print(a // b)  # floor division -> 3
print(a % b)   # modulus (remainder) -> 1
print(a ** b)  # exponentiation -> 1000


# Augmented assignment modifies the variable in place
x = 5
x += 3  # x = x + 3 -> 8
x *= 2  # x = x * 2 -> 16
x /= 4  # x = x / 4 -> 4.0 (becomes float)


# Comparison operators produce booleans
a = 5
b = 7
print(a > b)    # greater than -> False
print(a != b)   # not equal -> True


# Logical operators combine boolean expressions
age = 20
has_id = True
print(age > 18 and has_id)      # and -> True if both True
print(age < 18 or has_id)       # or -> True if any True
print(not has_id)               # not -> negation


# Bitwise operators operate on integer bit representations
a = 5   # 0101 in binary
b = 3   # 0011 in binary
print(a & b)  # bitwise AND -> 1 (0001)
print(a | b)  # bitwise OR  -> 7 (0111)
print(a ^ b)  # bitwise XOR -> 6 (0110)
print(~a)     # bitwise NOT -> -6 (two's complement)
print(a << 1)  # left shift -> 10
print(a >> 1)  # right shift -> 2


# Membership operator checks if a value is in a collection
lst = [1, 2, 3]
print(2 in lst)        # True
print(5 not in lst)    # True


# Identity vs equality: 'is' checks object identity, not value equality
a = [1, 2, 3]
b = a
c = [1, 2, 3]
print(a is b)   # True (same object)
print(a is c)   # False (different objects with same contents)


# --- Additional examples ---
# Operator precedence example
res = 2 + 3 * 4  # multiplication before addition -> 14
print("operator precedence 2 + 3 * 4 =", res)

# Use parentheses to change evaluation order
res2 = (2 + 3) * 4  # -> 20
print("with parentheses (2 + 3) * 4 =", res2)
