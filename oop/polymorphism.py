"""
Polymorphism - Quick Interview Notes
------------------------------------
- Same operation different behavior
- Types: Compile-time (method overloading), Runtime (method overriding)
"""

# Example: method overriding
class Parent:
    def greet(self):
        print("Hello from Parent")

class Child(Parent):
    def greet(self):
        print("Hello from Child")

c = Child()
c.greet()  # Hello from Child
