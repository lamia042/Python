"""
Functions - Quick Interview Notes
--------------------------------
- Reusable code blocks
- Define with def keyword
"""

# Basic function
def greet(name):
    return f"Hello, {name}!"

print(greet("Lamia"))

# Function with default argument
def add(a, b=5):
    return a + b

print(add(10), add(10,3))

# Lambda function (anonymous)
square = lambda x: x**2
print(square(4))
