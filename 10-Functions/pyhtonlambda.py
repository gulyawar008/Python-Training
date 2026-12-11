

# Lambda functions are anonymous functions defined using the lambda keyword. A lambda function can take any number of arguments, but can only have one expression. - are small, one-line functions that do not have a name.
# lambda arguments : expression

x = lambda a : a + 10
print(x(5))

y = lambda a, b : a * b
print(y(5, 6))

z = lambda a, b, c : a + b + c
print(z(1, 2, 3))



def myfunc(n):
    def multiplier(a):      # Same as: lambda a : a * n
        return a * n
    return multiplier

mydoubler = myfunc(2)       # mydoubler points to multiplier (with n=2 saved in closure)
print(mydoubler(11))        # Calls multiplier(11) -> 11 * 2 -> 22

mytripler = myfunc(3)       # mytripler points to multiplier (with n=3 saved in closure)
print(mytripler(11))        # Calls multiplier(11) -> 11 * 3 -> 33


# with the help of lambda
def myfunc(n):
  return lambda a : a * n

mydoubler = myfunc(2)

print(mydoubler(11))

mytripler = myfunc(3)
print(mytripler(11))


#with map
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)

#with filter
numbers = [1, 2, 3, 4, 5]
even = list(filter(lambda x: x % 2 == 0, numbers))
print(even)

#with sorted

words = ["apple", "pie", "banana", "cherry"]
print(sorted(words))                # ['apple', 'banana', 'cherry', 'pie']
print(sorted(words, reverse=True))  # ['pie', 'cherry', 'banana', 'apple']
print(sorted(words, key=len))       # ['pie', 'apple', 'banana', 'cherry'] (by length)
sorted_words = sorted(words, key=lambda x: len(x))
print(sorted_words)