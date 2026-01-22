"""
Decorators - Quick Interview Notes
----------------------------------
Theory:
- Decorator holo ekta function je onno function ke modify kore.
- Use cases: logging, timing, authentication, memoization.
- Decorator er maddhome original function er behavior change kora jay without modifying function code.
- Syntax: 
    @decorator_name
    def function():
        pass

- Function ke argument hishebe niye, new function return kore.
"""

# Example: Basic decorator
def decorator_func(func):
    def wrapper():
        print("Before function call")  # Extra behavior
        func()                         # Original function call
        print("After function call")   # Extra behavior
    return wrapper

@decorator_func
def say_hello():
    print("Hello Lamia!")

say_hello()
# Output:
# Before function call
# Hello Lamia!
# After function call
