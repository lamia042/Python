"""
Context Managers - Quick Interview Notes
----------------------------------------
Theory:
- Context manager resource manage kore (file, network, DB connection etc.).
- Use `with` statement for automatic cleanup.
- Advantage: exception handling automatic, no need to manually close.
- Custom context manager create korte `__enter__()` and `__exit__()` methods use hoy.
"""

# Example: File handling with context manager
with open("test.txt", "w") as f:
    f.write("Hello Lamia!")  # Auto close file after block

# Custom context manager
class MyContext:
    def __enter__(self):
        print("Entering context")  # Setup code
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Exiting context")   # Cleanup code

with MyContext() as c:
    print("Inside block")
# Output:
# Entering context
# Inside block
# Exiting context
# Custom context manager with exception handling