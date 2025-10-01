"""
Python Sets Refresher
Author: Abhishek
Purpose: Comprehensive walkthrough of Python set concepts, behaviors, and interview-relevant nuances.
"""

# 1. Set Creation
empty_set = set()               # Correct way to create an empty set
not_a_set = {}                  # This creates an empty dict, not a set
numbers = {1, 2, 3, 4, 5}
mixed = {1, "two", 3.0}

# 2. Uniqueness Property
dupes = {1, 2, 2, 3, 3, 3}
print(dupes)                    # Output: {1, 2, 3} — duplicates removed

# 3. Membership Testing
print(2 in numbers)             # True
print(10 not in numbers)        # True

# 4. Set Modification
numbers.add(6)                  # Add single element
numbers.update([7, 8, 9])       # Add multiple elements
numbers.discard(10)             # Safe removal — no error if not present
numbers.remove(9)               # Raises KeyError if not found
popped = numbers.pop()          # Removes arbitrary element

# 5. Set Operations
a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)                    # Union: {1, 2, 3, 4, 5}
print(a & b)                    # Intersection: {3}
print(a - b)                    # Difference: {1, 2}
print(a ^ b)                    # Symmetric difference: {1, 2, 4, 5}

# 6. Subset and Superset
print({1, 2} <= a)              # True — subset
print(a >= {1})                 # True — superset

# 7. Set Comprehensions
squares = {x**2 for x in range(10)}
evens = {x for x in range(20) if x % 2 == 0}

# 8. Iteration
for val in numbers:
    print(val)

# 9. Immutable Sets
immutable = frozenset([1, 2, 3])
# immutable.add(4)  # AttributeError — frozensets are immutable

# 10. Performance Tip
# Sets are optimized for fast membership checks — O(1) average time
# Lists take O(n) time for membership testing

# 11. Interview Nuances
# a. Set elements must be hashable
# set([[1, 2]]) → TypeError: list is unhashable
valid = {(1, 2), "hello", 42}   # Tuple is hashable

# b. Order is not guaranteed
# Sets are unordered — don't rely on element position

# c. Removing duplicates from a list
lst = [1, 2, 2, 3, 3, 3]
unique = list(set(lst))         # Fast deduplication

# d. Set vs List vs Dict
# Use sets when:
# - You need uniqueness
# - You care about fast membership testing
# - You don’t need ordering

# e. Set difference vs symmetric difference
x = {1, 2, 3}
y = {2, 3, 4}
print(x - y)                    # {1}
print(x ^ y)                    # {1, 4}

# f. Chaining operations
result = (a | b) - (a & b)      # Elements in either but not both

# g. Set unpacking
a, b, c = {10, 20, 30}          # Order not guaranteed — risky in practice

# h. Intersection with empty set
a = {1, 2, 3}
print(a & set())                # Always empty

# 12. Type Checking
print(isinstance(numbers, set))        # True
print(isinstance(immutable, frozenset))  # True

# 13. Final Tip
# Sets are powerful for:
# - Deduplication
# - Fast lookups
# - Mathematical set operations
# But avoid them when:
# - You need ordering
# - You need index-based access

# 14. Advanced Set Operations

# Setup
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# 1. Intersection → common elements
intersection = a & b
print("Intersection:", intersection)  # {3, 4}

# Also available via method:
print("Intersection (method):", a.intersection(b))

# 2. Difference → elements in 'a' not in 'b'
diff_a_b = a - b
print("Difference (a - b):", diff_a_b)  # {1, 2}

diff_b_a = b - a
print("Difference (b - a):", diff_b_a)  # {5, 6}

# 3. Symmetric Difference → elements in either set, but not both
sym_diff = a ^ b
print("Symmetric Difference:", sym_diff)  # {1, 2, 5, 6}

# Method version:
print("Symmetric Difference (method):", a.symmetric_difference(b))

# 4. Union → all unique elements from both sets
union = a | b
print("Union:", union)  # {1, 2, 3, 4, 5, 6}

# Method version:
print("Union (method):", a.union(b))

# 5. Chained Operations
# Elements in either set but not both, then subtract {1}
result = (a ^ b) - {1}
print("Chained Operation Result:", result)  # {2, 5, 6}

# 6. Subset and Superset Checks
print("Is a subset of union?", a.issubset(union))     # True
print("Is union a superset of b?", union.issuperset(b))  # True

# 7. Disjoint Sets → no common elements
x = {1, 2}
y = {3, 4}
print("Are x and y disjoint?", x.isdisjoint(y))  # True

# 8. Edge Case: Intersection with empty set
print("Intersection with empty set:", a & set())  # set()

# 9. Performance Insight
# Set operations like union, intersection, and difference are fast — typically O(n)
# Much faster than list-based equivalents due to hash-based implementation

# 10. Interview Tip:
# Use symmetric difference to detect mismatches between datasets
# Use intersection to find common tags, IDs, or keys
# Use difference to isolate missing or extra elements

# 15. Common Type Confusions in Set Operations

# a. {} creates a dict, not a set
empty_dict = {}
empty_set = set()
print(type(empty_dict))  # <class 'dict'>
print(type(empty_set))   # <class 'set'>

# b. int & set → TypeError
x = 5
# print(x & {1, 2, 3})  # ❌ TypeError: unsupported operand type(s) for &: 'int' and 'set'
print(x in {1, 2, 3})     # ✅ Use 'in' for membership testing

# c. set & set → Valid
a = {1, 2}
b = {2, 3}
print(a & b)              # ✅ Output: {2}

# d. list += int → TypeError
lst = [1, 2]
# lst += 3               # ❌ TypeError: can only concatenate list (not "int") to list
lst += [3]                # ✅ Output: [1, 2, 3]

# e. "Rolf", vs ("Rolf")
not_a_tuple = ("Rolf")    # Just a string
actual_tuple = ("Rolf",)  # ✅ Single-element tuple
packed_tuple = "Rolf",    # ✅ Also a tuple — comma defines it

# f. Unpacking sets → Risky due to unordered nature
s = {10, 20, 30}
a, b, c = s               # ✅ Works, but order is unpredictable
print(a, b, c)            # Values may vary across runs

# g. Mutable elements in sets → TypeError
# invalid_set = {[1, 2], 3}  # ❌ TypeError: unhashable type: 'list'
valid_set = {(1, 2), 3}      # ✅ Tuples are hashable

# h. Using set() on strings
chars = set("hello")
print(chars)              # ✅ Output: {'h', 'e', 'l', 'o'} — unique characters

# i. set vs frozenset
mutable = {1, 2, 3}
immutable = frozenset([1, 2, 3])
# immutable.add(4)        # ❌ AttributeError: 'frozenset' object has no attribute 'add'

# Interview Tip:
# Always check operand types before using set operators.
# Use isinstance() to confirm types when debugging or validating input.