"""
Operators - Quick Interview Notes
--------------------------------
1. Arithmetic: + - * / % // **
2. Comparison: == != > < >= <=
3. Assignment: = += -= *= /= 
4. Logical: and, or, not
5. Membership: in, not in
6. Identity: is, is not
"""

# Arithmetic
x, y = 10, 3
print(x+y, x-y, x*y, x/y, x//y, x**y)

# Comparison
print(x > y, x == y)

# Logical
print(x>5 and y<5, not x<5)

# Membership
lst = [1,2,3]
print(2 in lst, 5 not in lst)

# Identity
a = [1,2]
b = a
c = [1,2]
print(a is b, a is c)
