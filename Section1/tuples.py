"""
Python Tuples Refresher
Author: Abhishek
Purpose: Comprehensive walkthrough of Python tuple concepts, behaviors, and interview-relevant nuances.
"""

# 1. Tuple Creation
empty_tuple = ()
single_element = (42,)         # Comma is essential for single-element tuples
numbers = (1, 2, 3, 4)
mixed = (1, "two", 3.0, [4, 5])  # Tuples can hold mutable objects

# 2. Indexing and Slicing
print(numbers[0])              # First element
print(numbers[-1])             # Last element
print(numbers[1:3])            # Slice from index 1 to 2

# 3. Immutability
# numbers[0] = 10  # TypeError: tuples are immutable
# But mutable elements inside a tuple can be changed:
mixed[3][0] = 99
print(mixed)                   # Tuple unchanged, but list inside it is modified

# 4. Tuple Packing and Unpacking
a = 10
b = 20
packed = a, b                  # Tuple packing without parentheses
x, y = packed                  # Tuple unpacking
print(x, y)

# 5. Extended Unpacking
first, *middle, last = (1, 2, 3, 4, 5)
print(first, middle, last)

# 6. Tuple Methods
sample = (1, 2, 2, 3)
print(sample.count(2))         # Count occurrences
print(sample.index(3))         # First index of value

# 7. Tuple vs List
# Tuples are immutable, faster, and hashable (can be dict keys)
# Lists are mutable, slower, and unhashable

# 8. Performance Tip
import sys
print(sys.getsizeof([1, 2, 3]))   # More memory
print(sys.getsizeof((1, 2, 3)))   # Less memory

# 9. Tuples as Dictionary Keys
coords = {(0, 0): "Origin", (1, 2): "Point A"}
print(coords[(1, 2)])             # Works because tuples are hashable

# 10. Nested Tuples
nested = ((1, 2), (3, 4))
print(nested[1][0])               # Access inner tuple element

# 11. Tuple Comprehension? Not quite.
# No tuple comprehension syntax—use generator expressions
gen = (x**2 for x in range(5))    # This is a generator, not a tuple
print(tuple(gen))                 # Convert to tuple

# 12. Tuple Concatenation and Repetition
t1 = (1, 2)
t2 = (3, 4)
combined = t1 + t2
repeated = t1 * 3
print(combined, repeated)

# 13. Interview Nuances
# a. Tuples with mutable elements are not truly immutable
t = ([1, 2], 3)
t[0].append(99)
print(t)  # List inside tuple is modified

# b. Parentheses are optional in packing/unpacking
x, y = 1, 2
coords = 3, 4

# c. Tuple unpacking in loops
pairs = [(1, 'a'), (2, 'b')]
for num, char in pairs:
    print(num, char)

# d. Swapping variables
a, b = 5, 10
a, b = b, a
print(a, b)

# e. Avoid trailing comma confusion
not_a_tuple = (5)         # This is just an int
actually_a_tuple = (5,)   # This is a tuple

# f. Tuple immutability ≠ deep immutability
# Only the tuple structure is immutable, not its contents

# 14. Type Checking
print(isinstance(numbers, tuple))  # True

# 15. Final Tip
# Use tuples when:
# - You want fixed-size, read-only collections
# - You need hashable keys for dicts/sets
# - You care about performance and memory efficiency

# 16. Single-Element Tuple Syntax
tup = "Rolf",           # This is a tuple — comma makes it one
not_a_tuple = ("Rolf")  # This is just a string
actual_tuple = ("Rolf",)  # This is a tuple — parentheses + comma

# Interview Tip:
# The comma is what defines a tuple, not the parentheses.
# This often appears in MCQs or syntax-based questions.