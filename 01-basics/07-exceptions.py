"""
Exceptions — examples demonstrating common exceptions, try/except blocks,
finally and raising exceptions. Each block shows a typical pattern and a
short comment explaining best practices where helpful.
"""

# Examples of code that would raise exceptions (commented out because they
# would stop execution if left active). Uncomment to experiment in isolation.
# print(10 / 0)          # ZeroDivisionError
# int("abc")           # ValueError
# nums = [1, 2]
# print(nums[5])         # IndexError


# Handling a specific exception (ValueError)
try:
    x = int(input("Enter number: "))
except ValueError:
    print("Please enter a valid number!")


# Handling multiple specific exceptions separately
try:
    a = 10 / int(input("Enter number: "))
except ZeroDivisionError:
    print("You cannot divide by zero!")
except ValueError:
    print("Invalid numeric input!")


# Catching multiple exception types in a single except clause
try:
    # risky code example results in ValueError
    x = 10 / int("abc")
except (ValueError, ZeroDivisionError):
    print("Bad input or division issue")


# Using finally to execute cleanup code regardless of exceptions
try:
    file = open("data.txt")
except FileNotFoundError:
    print("File missing")
finally:
    print("Always execute this")


# Using a bare except is discouraged because it catches all exceptions.
# Prefer listing specific exception types.
try:
    x = int("10")
except Exception as e:
    print("Error", e)
else:
    print("No errors!")


# Raising an exception intentionally when a precondition fails
age = 14
if age < 18:
    raise ValueError("Age must be 18 or above")


# --- Additional examples ---
# Prefer 'with' for files — it ensures the file is closed automatically
try:
    with open("data.txt", "r") as f:
        contents = f.read()
        print("Read data length:", len(contents))
except FileNotFoundError:
    print("File not found (demonstration) — use 'with' for safety")

# Defining and raising a custom exception type


class AgeError(ValueError):
    pass


def check_age(a: int):
    if a < 18:
        raise AgeError("Custom: age must be at least 18")


try:
    check_age(16)
except AgeError as e:
    print("Caught custom exception:", e)
