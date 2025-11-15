"""
Conditions — examples of if/elif/else, nested conditions, ternary expressions,
and a match/case example (Python 3.10+).
"""

# Simple if statement
age = 20
if age >= 18:
    print("Adult")  # executed when condition is True


# if/else for two-way decision
if age >= 18:
    print("Adult")
else:
    print("Minor")


# if/elif/else for multi-way decision on numeric ranges
marks = 75
if marks >= 90:
    print("A")
elif marks >= 75:
    print("B")
elif marks >= 60:
    print("C")
else:
    print("D")


# Nested condition example — check age and then check id (assume has_id variable)
has_id = True
if age > 18:
    if has_id:
        print("Entry allowed")
    else:
        print("ID required")


# Ternary (inline if) assigns based on condition
status = "Adult" if age >= 18 else "Minor"
print(status)


# Structural pattern matching (match/case) — available in Python 3.10+
day = 3
match day:
    case 1:
        print("Mon")
    case 2:
        print("Tue")
    case _:
        print("Unknown")


# --- Additional examples ---
# '==' vs 'is' reminder: '==' checks value equality, 'is' checks identity
a = [1, 2]
b = a
c = [1, 2]
print(a == c)  # True: values equal
print(a is c)  # False: different objects
