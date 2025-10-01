"""
dictionaries.py

Comprehensive reference for Python dictionaries.
From basics to advanced usage, performance tips, and idiomatic patterns.
Curated for automation architects, framework designers, and curious minds.
"""

# -------- Basics: Creation & Access
# Creating dictionaries
empty_dict = {}
person = {"name": "Alice", "age": 30, "is_admin": False}

# Accessing values
name = person["name"]         # Raises KeyError if key doesn't exist
age = person.get("age")       # Returns None if key doesn't exist
default_role = person.get("role", "user")  # Default fallback

# Adding or updating
person["email"] = "alice@example.com"
person["age"] = 31  # Update

# Deleting keys
del person["is_admin"]
removed = person.pop("email", None)  # Safe removal

# -------- Iteration Patterns
# Keys, values, items
for key in person.keys():
    print(key)

for value in person.values():
    print(value)

for key, value in person.items():
    print(f"{key}: {value}")

# Dictionary comprehension
squared = {x: x**2 for x in range(5)}  # {0:0, 1:1, 2:4, ...}

# -------- Built-in Methods
# Common methods
person.clear()               # Empties the dictionary
person.copy()                # Shallow copy
person.update({"age": 35})   # Merge/update
person.setdefault("role", "user")  # Insert if missing

# Dictionary views (live)
keys_view = person.keys()
values_view = person.values()
items_view = person.items()

# -------- Nested Dictionaries
# Multi-level structure
users = {
    "alice": {"email": "a@example.com", "role": "admin"},
    "bob": {"email": "b@example.com", "role": "user"}
}

# Accessing nested values
role = users["alice"]["role"]

# Safe access with get
role = users.get("charlie", {}).get("role", "guest")

# -------- Advanced Patterns
# Using dict with zip
keys = ["a", "b", "c"]
values = [1, 2, 3]
combined = dict(zip(keys, values))

# Inverting a dictionary
inverted = {v: k for k, v in combined.items()}

# Filtering
filtered = {k: v for k, v in combined.items() if v > 1}

# Merging (Python 3.9+)
merged = dict1 | dict2

# -------- Defaultdict & Counter (from collections)
from collections import defaultdict, Counter

# defaultdict avoids KeyError
dd = defaultdict(list)
dd["a"].append(1)

# Counter for frequency
c = Counter("banana")  # {'b':1, 'a':3, 'n':2}

# -------- Performance Tips
"""
1. Dictionary lookups are O(1) on average.
2. Avoid using mutable types as keys.
3. Prefer .get() over try/except for missing keys.
4. Use defaultdict for aggregation-heavy workflows.
"""

# -------- Immutable Keys and & Hasing
# Valid keys: int, float, str, tuple (if all elements are hashable)
valid = {(1, 2): "tuple key"}

# Invalid: list, dict
# invalid = {[1, 2]: "bad"}  # Raises TypeError

# -------- Dictionary vs JSON
import json

# Convert to JSON
json_str = json.dumps(person)

# Convert back
person_dict = json.loads(json_str)

# -------- Idomatic Patterns
# Safe increment
counts = {}
for item in ["a", "b", "a"]:
    counts[item] = counts.get(item, 0) + 1

# Grouping
groups = defaultdict(list)
for name, group in [("Alice", "A"), ("Bob", "B"), ("Charlie", "A")]:
    groups[group].append(name)

# -------- Edge Cases & Gotchas
# dict.fromkeys() creates shared references.
d = dict.fromkeys(["a", "b"], [])
d["a"].append(1)
print(d)  # {'a': [1], 'b': [1]}
# Dictionary keys are case-sensitive.
# Python 3.7+ maintains insertion order.

# -------- Philosophical Quirks
# "There should be one-- and preferably only one --obvious way to do it." - The Zen of Python
# Dictionaries embody this principle by providing a clear, efficient way to map keys to values.
# Dictionaries are the soul of Python’s object model. Even classes are just dictionaries with behavior
print(type.__dict__)  # Meta-level dictionary
