def get_greeting():
    x = 9

message = get_greeting()
print(message)



def my_function(name = "friend"):
  print("Hello", name)

my_function("Emil")
my_function("Tobias")
my_function()
my_function("Linus")

def my_sum(a = 33, b = 2):
  return a + b  

print(my_sum(8, 9))
print(my_sum(5))

print(my_sum())


'''
def my_sum(a = 33, b):
  return a + b

print(my_sum(8, 9))
'''

def my_func(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(my_func(1, 2, 3, 4))

def my_func2(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

my_func2(name="Emil", age=25)
my_func2(city="Oslo", hobby="coding")




def my_func3(title, *args, **kwargs):
    print("Title:", title)
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)