"""
Loops — examples of while and for loops, nested loops, loop control statements
(break/continue) and loop/while with else behaviour.
"""

# while loop: repeat while condition is True
count = 1
while count <= 5:
    print(count)
    count += 1


# for loop over range (0..4)
for i in range(5):
    print(i)


# Examples of range() signatures
range(5)        # generates 0,1,2,3,4
range(2, 10)    # generates 2..9
range(1, 10, 2)  # generates 1,3,5,7,9 (step 2)


# Iterate over characters in a string
for ch in "python":
    print(ch)

# Iterate over list elements
for x in [10, 20, 30]:
    print(x)

# Iterate over dictionary items
for key, value in {"a": 1, "b": 2}.items():
    print(key, value)


# Nested loops example
for i in range(3):
    for j in range(2):
        print(i, j)


# Using continue to skip an iteration and break to exit the loop
for i in range(5):
    if i == 2:
        continue  # skip printing 2
    if i == 4:
        break     # stop loop when i == 4
    print(i)


# The optional else on a for-loop executes only if loop completes
for i in range(5):
    if i == 3:
        break
else:
    print("Loop completed without break")


# while loop with else: else runs when loop condition becomes False (not broken)
x = 3
while x > 0:
    x -= 1
else:
    print("Finished normally")


# --- Additional examples ---
# enumerate: get index and value from an iterable
for idx, val in enumerate(["a", "b", "c"]):
    print(idx, val)

# zip: iterate two sequences in parallel
for x, y in zip([1, 2, 3], ["one", "two", "three"]):
    print(x, y)

# List comprehensions — concise way to build lists
squared = [n * n for n in range(6)]
print("squared:", squared)

# Dictionary comprehension
square_map = {n: n * n for n in range(5)}
print("square_map:", square_map)
