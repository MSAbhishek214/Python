"""
Python Lists Refresher
Author: Abhishek
Purpose: Comprehensive walkthrough of Python list concepts, behaviors, and interview-relevant nuances.
"""

# 1. List Creation
empty_list = []
numbers = [1, 2, 3, 4, 5]
mixed = [1, "two", 3.0, [4, 5]]
nested = [[1, 2], [3, 4]]

# 2. Indexing and Slicing
print(numbers[0])         # First element
print(numbers[-1])        # Last element
print(numbers[1:4])       # Slice from index 1 to 3
print(numbers[:3])        # First three elements
print(numbers[::2])       # Every second element

# 3. List Modification
numbers[0] = 10           # Modify element
numbers[1:3] = [20, 30]   # Modify slice
numbers.append(6)         # Add to end
numbers.insert(2, 99)     # Insert at index
numbers.extend([7, 8])    # Add multiple elements

# 4. List Removal
numbers.remove(99)        # Remove by value (first match)
del numbers[0]            # Delete by index
popped = numbers.pop()    # Remove and return last element

# 5. Searching and Counting
print(numbers.index(30))  # First index of value
print(numbers.count(20))  # Count occurrences

# 6. Sorting and Reversing
unsorted = [5, 2, 9, 1]
unsorted.sort()           # In-place sort
print(unsorted)
unsorted.sort(reverse=True)
print(unsorted)

sorted_copy = sorted(numbers)  # Returns a new sorted list
reversed_copy = list(reversed(numbers))

# 7. List Comprehensions
squares = [x**2 for x in range(10)]
evens = [x for x in range(20) if x % 2 == 0]
matrix = [[i * j for j in range(3)] for i in range(3)]

# 8. Membership Testing
print(3 in numbers)
print(100 not in numbers)

# 9. Iteration
for num in numbers:
    print(num)

# 10. Copying Lists
original = [1, 2, 3]
shallow_copy = original[:]         # Slice copy
copy_via_list = list(original)     # Constructor copy
import copy
deep_copy = copy.deepcopy(mixed)   # Deep copy for nested lists

# 11. List vs Tuple Nuance
immutable_tuple = tuple(original)
# Lists are mutable, tuples are not—important for hashability and performance.

# 12. Aliasing Pitfall
alias = original
alias[0] = 99
print(original)  # Shows 99 — both refer to same object

# 13. List as Stack or Queue
stack = []
stack.append(1)
stack.append(2)
stack.pop()       # LIFO

from collections import deque
queue = deque()
queue.append(1)
queue.append(2)
queue.popleft()   # FIFO

# 14. Interview Nuances
# a. Avoid modifying a list while iterating over it
nums = [1, 2, 3, 4]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)  # Risky: modifies list during iteration
# Better: use list comprehension or iterate over a copy

# b. Sorting with custom keys
words = ["apple", "banana", "cherry"]
words.sort(key=len)  # Sort by length

# c. Flattening a nested list
nested = [[1, 2], [3, 4], [5]]
flat = [item for sublist in nested for item in sublist]

# d. Unpacking lists
a, b, *rest = [10, 20, 30, 40]
print(a, b, rest)

# e. Memory and performance
import sys
print(sys.getsizeof(numbers))  # Size in bytes

# f. Avoid using list += with non-list types
# numbers += 5  # TypeError
numbers += [5]  # Valid

# g. Beware of mutable default arguments
def append_to_list(val, lst=[]):
    lst.append(val)
    return lst

print(append_to_list(1))  # [1]
print(append_to_list(2))  # [1, 2] — same list reused!

# Fix:
def append_to_list_safe(val, lst=None):
    if lst is None:
        lst = []
    lst.append(val)
    return lst

# 15. Advanced Comprehensions
pairs = [(x, y) for x in range(3) for y in range(3) if x != y]

# 16. Enumerate and Zip
for idx, val in enumerate(numbers):
    print(f"Index {idx}: Value {val}")

names = ["Alice", "Bob"]
scores = [85, 90]
for name, score in zip(names, scores):
    print(f"{name} scored {score}")

# 17. List unpacking with *
def sum_all(*args):
    return sum(args)

print(sum_all(*[1, 2, 3]))  # Unpacks list into arguments

# 18. List Multiplication Nuance
zeros = [0] * 5
nested_zeros = [[0] * 3] * 3
nested_zeros[0][0] = 1
print(nested_zeros)  # All rows affected — shared references!

# Fix:
safe_nested = [[0 for _ in range(3)] for _ in range(3)]

# 19. Type Checking
print(isinstance(numbers, list))  # True

# 20. Final Tip
# Lists are versatile but mutable—always be mindful of side effects,
# especially when passing them between functions or storing shared state.