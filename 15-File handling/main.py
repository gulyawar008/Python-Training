
#"r" - Read - Default value. Opens a file for reading, error if the file does not exist
# "a" - Append - Opens a file for appending, creates the file if it does not exist
#  "w" - Write - Opens a file for writing, creates the file if it does not exist
# "x" - Create - Creates the specified file, returns an error if the file exists
# "b" - Binary - Opens a file in binary mode (e.g., for images)

# "t" - Text - Default mode. Opens a file in text mode (e.g., for reading and writing strings)

# Make sure the file exists, or else you will get an error.
f = open("demofile.txt", "rt")
print(f.read())


f.close()

file = open("C:\\Users\\gulyawar.a\\Downloads\\AI+Prompt.txt", "rt")
print(file.read())
file.close()


# with statement automatically closes the file after the block ends
with open("demofile.txt") as f:
  print(f.read())



print("******************Reading first 5 characters:*********************")
with open("demofile.txt") as f:
  print(f.read(5))


print("******************Reading first line:*********************")

with open("demofile.txt") as f:
  print(f.readline())  # Reads the first line of the file
  print(f.readline())  # Reads the second line of the file
  print(f.readline())  # Reads the third line of the file
  print(f.readline())  # Reads the fourth line of the file



