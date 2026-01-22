"""
Inheritance - Quick Interview Notes
-----------------------------------
- Child class inherits parent class properties & methods
- Types: Single, Multiple, Multilevel, Hierarchical, Hybrid
"""

class Parent:
    def func1(self):
        print("Parent method")

class Child(Parent):
    def func2(self):
        print("Child method")

c = Child()
c.func1()  # from parent
c.func2()  # from child
