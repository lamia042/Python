"""
Python Data Types - Quick Interview Notes
-----------------------------------------
- Python is dynamically typed, so variables don't need explicit declaration.
- Common data types:
    1. Numeric: int, float, complex
    2. Sequence: list, tuple, range
    3. Text: str
    4. Mapping: dict
    5. Set Types: set, frozenset
    6. Boolean: bool
    7. NoneType: None
"""

# 1️⃣ Numeric Types
a = 10           # int
b = 10.5         # float
c = 3 + 4j       # complex

print(type(a), type(b), type(c))  # <class 'int'> <class 'float'> <class 'complex'>

# 2️⃣ Sequence Types
my_list = [1, 2, 3]
my_tuple = (4, 5, 6)
my_range = range(5)

print(my_list, my_tuple, list(my_range))  # [1,2,3] (4,5,6) [0,1,2,3,4]

# 3️⃣ Text Type
name = "Lamia"
print(name, type(name))  # Lamia <class 'str'>

# 4️⃣ Mapping Type
my_dict = {"name": "Lamia", "age": 20}
print(my_dict, type(my_dict))  # {'name':'Lamia','age':20} <class 'dict'>

# 5️⃣ Set Types
my_set = {1, 2, 3, 3}
my_frozenset = frozenset([4, 5, 6])

print(my_set, my_frozenset)  # {1,2,3} frozenset({4,5,6})

# 6️⃣ Boolean Type
flag = True
print(flag, type(flag))  # True <class 'bool'>

# 7️⃣ NoneType
value = None
print(value, type(value))  # None <class 'NoneType'>

# ✅ Quick type conversions
x = 10
y = float(x)   # int -> float
z = str(x)     # int -> str
print(y, z, type(y), type(z))


"""
Tips:
- int, float, complex er operation & type() check korte hobe.
- list vs tuple: list mutable, tuple immutable
- dict: key-value store, fast lookup
- set: unique elements, unordered
- bool: True or False
- None: absence of value
"""
# Type conversions
num = 15    
print(float(num), str(num))  # 15.0 '15'
print(list(my_tuple), tuple(my_list))  # [4,5,6] (1,2,3)
print(set(my_list), frozenset(my_set))  # {1,2,3} frozenset({1,2,3})
print(int(b), complex(a))  # 10 10+0j

