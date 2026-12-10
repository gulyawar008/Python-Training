

# "a" - Append - will append to the end of the file

# "w" - Write - will overwrite any existing content

# "x" - create - will create a new file, but will fail if the file already exists


with open("sample.txt", "a") as f:
  f.write("Now the file has more content!")

#open and read the file after the appending:
with open("sample.txt") as f:
  print(f.read())


with open("sample.txt", "w") as f:
  f.write("Woops! I have deleted the content!")

#open and read the file after the overwriting:
with open("sample.txt") as f:
  print(f.read())


#  If the file already exists, an error will be raised.
f = open("myfile.txt", "x")
f.close()