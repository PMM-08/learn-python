# Variables — Basic examples of assigning values to variables and printing them

# Assign integer 5 to variable `x`
x = 5

# Assign string 'PMM' to variable `y`
y = "PMM"

# Multiple assignment: assign 1->a, 2->b, 3->c in a single statement
a, b, c = 1, 2, 3

# Print `x` with its value and type to make the output self-explanatory
print(f"x = {x} (type: {type(x).__name__})")

# Print `y` with its value and type
print(f"y = {y} (type: {type(y).__name__})")

# Print multiple variables in a single, formatted string
print(f"a = {a}, b = {b}, c = {c}")


# --- Additional examples ---
# Swapping variables without a temp variable (Pythonic)
a, b = b, a
print(f"After swap: a = {a}, b = {b}")

# Extended unpacking (star expression)
nums = [1, 2, 3, 4, 5]
first, *middle, last = nums
print(f"first={first}, middle={middle}, last={last}")

# Type annotations (optional but useful for documentation/static checkers)
x: int = 10  # annotate x as int
name: str = "Learner"
print(x, name)
