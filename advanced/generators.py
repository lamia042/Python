"""
Generators - Quick Interview Notes
----------------------------------
Theory:
- Generator ek dhoroner iterable object, je memory efficient, karon ek sathe sob item store kore na.
- `yield` keyword use kore next value generate kore.
- Large data set er jonno suitable (list er cheye memory efficient).
- Generator expression diye o generator create kora jay: (x*x for x in range(n))

Key points:
- Function er moddhe `yield` use korle generator return hoy.
- Looping er somoy value one by one generate hoy.
"""

# Example: Generator function
def my_generator(n):
    for i in range(n):
        yield i*i

gen = my_generator(5)
for val in gen:
    print(val)
# Output: 0 1 4 9 16

# Example: Generator expression
gen_exp = (x*x for x in range(5))
print(list(gen_exp))  # [0,1,4,9,16]
