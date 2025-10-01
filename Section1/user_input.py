"""
INPUT HANDLING:
- input() always returns a string, even if the user types a number.
- So we must convert it to an integer before doing math.

TYPE CONVERSION:
- int(age) transforms the string into a number.
- This is crucial for arithmetic operations like multiplication.

TIME MATH:
- Multiplying age by 12 gives total months lived.
- A simple example of unit conversion logic.

FORMATTED OUTPUT:
- f-strings allow embedding variables directly into strings.
- Cleaner and more readable than concatenation.

LEARNING TIP:
- Always validate user input in real-world apps.
- Here, we assume the user enters a valid number — but what if they don’t?
"""
age = input("Enter your age: ")
months = int(age) * 12
print(f"You are {age} years old or {months} months old.")