"""
Data Types — short demonstrations of Python's built-in types and conversions.

This file shows examples of common data types, simple conversions and the
use of isinstance(). Each assignment/example is commented to explain its
purpose for a beginner learner.
"""

# Text type: a str holding text
x = "Hello World"  # x is a string here

# Integer type
x = 20  # x now holds an int

# Floating-point type
x = 20.5  # x now holds a float

# Complex number (real + imaginary j)
x = 1j

# List (ordered, mutable sequence)
x = ["apple", "banana", "cherry"]

# Tuple (ordered, immutable sequence)
x = ("apple", "banana", "cherry")

# range object (commonly used in for-loops)
x = range(6)

# Dictionary (mapping of keys to values)
x = {"name": "John", "age": 36}

# Set (unordered collection of unique values)
x = {"apple", "banana", "cherry"}

# frozenset (immutable set)
x = frozenset({"apple", "banana", "cherry"})

# Boolean
x = True

# Bytes (immutable sequence of bytes)
x = b"Hello"

# bytearray (mutable sequence of bytes)
x = bytearray(5)

# memoryview (view of another binary object)
x = memoryview(bytes(5))

# NoneType: represents absence of value
x = None

# Simple example to show type() — use separate variable to avoid confusion
y = "Hello World"
print(type(y))  # prints: <class 'str'>

# Converting between types using constructors
sx = str(3)    # sx will be '3' (string)
iy = int(3)    # iy will be 3 (int)
fz = float(3)  # fz will be 3.0 (float)

# isinstance checks whether an object is an instance of a type
is_int = isinstance(5, int)
print(is_int)  # True


# --- Additional examples ---
# Mutability: lists are mutable, tuples are not
lst = [1, 2, 3]
tpl = (1, 2, 3)
lst[0] = 10  # allowed
print("list after change:", lst)
try:
    tpl[0] = 10  # will raise TypeError
except TypeError:
    print("tuples are immutable")

# dict access and get() with default
person = {"name": "Alice", "age": 30}
print(person["name"])          # KeyError if missing
print(person.get("city", "Unknown"))  # safer access with default

# set operations
s1 = {1, 2, 3}
s2 = {3, 4, 5}
print("union:", s1 | s2)
print("intersection:", s1 & s2)
