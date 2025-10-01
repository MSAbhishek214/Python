"""
LOGICAL OPERATORS:
- 'and', 'or', and 'not' are used to combine or invert boolean expressions.
- These are foundational for decision-making in code.

BOOLEAN VARIABLES:
- is_student and is_employed are set manually here, but could come from user input or system state.

DISCOUNT ELIGIBILITY LOGIC:
- Student discount: True if the person is a student OR not employed.
- Employee discount: True if employed AND not a student.
- Both discounts: True only if both student AND employed.

ORDER OF OPERATIONS:
- 'not' has higher precedence than 'and'/'or', so it's evaluated first.
- Parentheses can be used to make logic clearer or override default precedence.

LEARNING TIP:
- Try toggling the boolean values to see how eligibility changes.
- Useful for modeling real-world conditions like access control or feature flags.
"""
is_student = True
is_employed = True

is_eligible_for_student_discount = is_student or not is_employed
print("Eligible for student discount:", is_eligible_for_student_discount)

is_eligible_for_employee_discount = is_employed and not is_student
print("Eligible for employee discount:", is_eligible_for_employee_discount)

is_eligible_for_both_discounts = is_student and is_employed
print("Eligible for both discounts:", is_eligible_for_both_discounts)

# bool function can convert values to boolean
print(bool(1))  # True
print(bool(0))  # False
print(bool(""))  # False
print(bool("Hello"))  # True
print(bool([]))  # False
print(bool([1, 2, 3]))  # True
print(bool(None))  # False
# so on and so forth