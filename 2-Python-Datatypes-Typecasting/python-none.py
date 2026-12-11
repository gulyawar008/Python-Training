

x = None
print(x)
print(type(x))


print(bool(None))

result = None
if result is None:
  print("No result yet")
else:
  print("Result is ready")


  #function returning None

def myfunc():
  x = 5

x = myfunc()
print(x)