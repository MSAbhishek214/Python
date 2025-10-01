a_string = "This is a string"
another_string = "This is another string"
a_long_string = """
This is python string
using triple single quotes
"""
another_long_string = """
This is python string
using triple double quotes
"""

print(a_string)
print(another_string)
print(a_long_string)
print(another_long_string)

# you can also see how the strings are represented before they are printed

print(
    repr(a_string)
)  # Even though I used double quotes, internally its reprsented using single quotes for clarity

print(
    repr(another_string)
)

print(
    repr(a_long_string)
)

print(
    repr(another_long_string)
)

age = 24
print("Your age is " + str(age))