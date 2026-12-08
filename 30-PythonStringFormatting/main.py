
price = 59
txt = f"The price is {price} dollars"
print(txt)

price = 59
txt = f"The price is {price:.2f} dollars"
print(txt)

price = 59
tax = 0.25
txt = f"The price is {price + (price * tax)} dollars"
print(txt)

def myconverter(x):
  return x * 0.3048

txt = f"The plane is flying at a {myconverter(30000)} meter altitude"
print(txt)

price = 49
txt = "The price is {} dollars"
print(txt.format(price))

# using multiple placeholders
quantity = 3
txt2 = "The price is {} dollars and the quantity is {}"
print(txt2.format(price, quantity))

# using named placeholders
txt3 = "The price is {p} dollars and the quantity is {q}"
print(txt3.format(p=price, q=quantity))

# using f-strings (Python 3.6+)
print(f"The price is {price} dollars and the quantity is {quantity}")

quantity = 3
itemno = 567
price = 49
myorder = "I want {0} pieces of item number {1} for {2:.2f} dollars."
print(myorder.format(quantity, itemno, price))


age = 36
name = "John"
txt = "His name is {1}. {1} is {0} years old."
print(txt.format(age, name))


myorder = "I have a {carname}, it is a {model}."
print(myorder.format(carname = "Ford", model = "Mustang"))