"""
Input Basics — examples showing how to read user input and convert types.

Notes:
- input() always returns a string. Use int(), float(), map() or other
	conversion helpers to turn input into numeric types.
"""

# Read raw input (always a string). Good for simple echo programs.
value = input("Enter something: ")  # e.g. user types: hello
print("You entered:", value)

# Convert input to integer and float when numeric values are expected
age = int(input("Enter your age: "))        # raises ValueError on bad input
height = float(input("Enter height: "))    # convert to float
print("Age:", age)
print("Height:", height)

# Reading multiple values on one line: split() separates by whitespace by default
raw_a, raw_b = input("Enter two numbers: ").split()  # returns strings
print(raw_a, raw_b)

# Convert the two values to int using map and sum them
a, b = map(int, input("Enter two numbers: ").split())
print(a + b)

# Splitting by a custom separator (e.g. comma) produces a list of strings
x = input("Enter values separated by comma: ").split(",")
# strip whitespace from each item for cleaner results
x = [item.strip() for item in x]
print(x)  # x will be a list of strings


# --- Additional examples ---
def safe_int_input(prompt: str, default: int = 0) -> int:
    """Prompt for integer input and return a default on invalid input."""
    try:
        return int(input(prompt))
    except ValueError:
        print("Invalid input, using default:", default)
        return default


# Example usage (safe, returns default if user types non-integer)
age = safe_int_input("Enter your age (safe): ", default=18)
print("age (safe):", age)
