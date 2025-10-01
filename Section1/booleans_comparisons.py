"""
BOOLEAN LOGIC:
- Expressions like age < 18 and age >= 18 return True or False.
- These are stored in variables for clarity and reuse.

AGE THRESHOLDING:
- Common age-based conditions (like adulthood) use comparison operators.
- This snippet checks if someone is underage or an adult based on age 18.

VARIABLE NAMING:
- under_age and adult are descriptive and readable.
- Good practice: name variables based on what they represent, not how.

PRINTING BOOLEANS:
- print() can directly show boolean values.
- Useful for debugging or understanding logic flow.

LEARNING TIP:
- Try changing the age value to test different outcomes.
- Helps reinforce how conditionals behave with different inputs.
"""
age = 18
under_age = age < 18
adult = age >= 18
print("Under age:", under_age)
print("Adult:", adult)

