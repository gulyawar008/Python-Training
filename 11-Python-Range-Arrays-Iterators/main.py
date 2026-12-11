#Range function


x = range(5)
print(x)

print(type(x))

for i in range(5):
  print(i)

for i in range(2, 7):
  print(i)

print("Range with step 2:********************************")
for i in range(1, 10, 2):
  print(i)


 # Convert the range object to a list to see all its elements
print(list(x)) 
print(list(range(5, 20, 3)))
print(list(range(1, 6)))


#slicing ranges-  ranges can be sliced to extract a subsequence
r = range(10)
print(r[2])
print(r[:3])

#Membership testing
r = range(0, 10, 2)
print(6 in r)
print(7 in r)


r = range(0, 10, 2)
print(len(r))