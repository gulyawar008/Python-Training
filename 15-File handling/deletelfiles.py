

import os
# os.remove("demofile.txt")  #--> will remove error

# check if the file exists before trying to delete it
if os.path.exists("sample2.txt"):
  os.remove("sample2.txt")
else:
  print("The file does not exist")


# check if the folder exists before trying to delete it
# You can only remove empty folders.
if os.path.exists("myfolder"):
  os.rmdir("myfolder")
else:
  print("The folder does not exist")
