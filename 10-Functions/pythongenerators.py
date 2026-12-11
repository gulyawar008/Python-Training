
#Unlike return, which terminates the function, yield pauses it and can be called multiple times.
from doctest import Example


def count_up_to(n):
  count = 1
  while count <= n:
    yield count
    count += 1

for num in count_up_to(5):
  print(num)


  # Normal function: builds the entire list in memory before returning
def squares_list(n):
    result = []
    for i in range(n):
        result.append(i * i)
    return result

# Generator function: produces one square at a time
def squares_gen(n):
    for i in range(n):
        yield i * i

g = squares_gen(3)
print(g)         # <generator object squares_gen at 0x...>  (body hasn't run yet!)

print(next(g))   # 0
print(next(g))   # 1
print(next(g))   # 4
#print(next(g))   # Raises StopIteration!



def counter():
    print("Step A: starting")
    yield 1
    print("Step B: middle")
    yield 2
    print("Step C: finishing")

gen = counter()     # Phase 1
x = next(gen)       # Phase 2a
y = next(gen)       # Phase 2b
# next(gen)         # Phase 2c -> would raise StopIteration


#gen saves memroy

def large_sequence(n):
  for i in range(n):
    yield i

# This doesn't create a million numbers in memory
gen = large_sequence(1000000)
print(next(gen))
print(next(gen))
print(next(gen))


# 

# Generator Expressions - Similar to list comprehensions, you can create generators using generator expressions with parentheses instead of square brackets:

#List comprehension vs generator expression:

# List comprehension - creates a list
list_comp = [x * x for x in range(5)]
print(list_comp)

# Generator expression - creates a generator
gen_exp = (x * x for x in range(5))
print(gen_exp)
print(list(gen_exp))

total = sum(x * x for x in range(10))
print(total)



def fibonacci():
  a, b = 0, 1
  while True:
    yield a
    a, b = b, a + b

# Get first 100 Fibonacci numbers
gen = fibonacci()
for _ in range(100):
  print(next(gen))


# send() allows you to send a value into a generator. The value is returned by the yield expression inside the generator.

def echo_generator():
  while True:
    received = yield
    print("Received:", received)

gen = echo_generator()
next(gen) # Prime the generator
gen.send("Hello")
gen.send("World")

#close() allows you to stop a generator

def my_gen():
  try:
    yield 1
    yield 2
    yield 3
  finally:
    print("Generator closed")

gen = my_gen()
print(next(gen))
gen.close()