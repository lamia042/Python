"""
Encapsulation - Quick Interview Notes
--------------------------------------
- Wrapping data & methods together
- Private variables: prefix with __ (double underscore)
"""

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary  # private

    def get_salary(self):
        return self.__salary

    def set_salary(self, amount):
        if amount > 0:
            self.__salary = amount

e = Employee("Lamia", 50000)
print(e.get_salary())
e.set_salary(60000)
print(e.get_salary())
