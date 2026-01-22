"""
Classes & Objects - Quick Interview Notes
------------------------------------------
- Class: blueprint
- Object: instance of class
- Syntax:
    class ClassName:
        def __init__(self, params):
            self.attr = value

- __init__(): constructor
- self: current object reference
"""

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        return f"Name: {self.name}, Age: {self.age}"

# Object creation
s1 = Student("Lamia", 20)
print(s1.info())
