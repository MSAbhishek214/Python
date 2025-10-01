"""
f-Strings (formatted string literals) were introduced in Python 3.6. They provide a way to embed expressions inside string literals, using curly braces {}.
The syntax for f-strings is to prefix the string with the letter 'f' or 'F'.
It is a more readable and concise way to format strings compared to older methods like %-formatting or str.format() method.
They also support multi-line strings using triple quotes.
They can include any valid Python expression inside the curly braces, including function calls and arithmetic operations.
But they cannot include backslashes or escape sequences directly inside the curly braces.
They are evaluated at runtime, which means that the expressions inside the curly braces are evaluated when the f-string is created.
Also they cannot track changes to variables after the f-string is created.
"""

name = "Abhi"
greeting = f"Hello, {name}!"
print(greeting)

name = "Dark"
greeting = f"Hello, {name}!"
print(greeting)
