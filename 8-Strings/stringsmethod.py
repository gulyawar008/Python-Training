# String methods

txt = "hello world"
print(txt.upper())
print(txt.lower())
print(txt.capitalize())
print(txt.title())
print(txt.strip())  # Remove leading and trailing whitespace
print(txt.replace("world", "there"))  # Replace a substring with another substring  
print(txt.split())  # Split the string into a list of words
print(txt.find("world"))  # Find the index of the first occurrence of a substring
print(txt.count("l"))  # Count the number of occurrences of a substring
print(txt.startswith("hello"))  # Check if the string starts with a specific substring
print(txt.endswith("world"))  # Check if the string ends with a specific substring
print(txt.isalpha())  # Check if all characters in the string are alphabetic
print(txt.isdigit())  # Check if all characters in the string are digits
print(txt.isalnum())  # Check if all characters in the string are alphanumeric
print(txt.islower())  # Check if all characters in the string are lowercase
print(txt.isupper())  # Check if all characters in the string are uppercase
print(txt.istitle())  # Check if the string follows title case
print(txt.isprintable())  # Check if all characters in the string are printable
print(txt.isascii())  # Check if all characters in the string are ASCII
print(txt.endswith("world"))  # Check if the string ends with a specific substring
print(txt.isidentifier())  # Check if the string is a valid identifier
print(txt.swapcase())  # Swap the case of all characters in the string  

print(txt.center(20))  # Center the string within a specified width
print(txt.ljust(20))   # Left-justify the string within a specified width
print(txt.rjust(20))   # Right-justify the string within a specified width
print(txt.zfill(20))   # Pad the string with zeros on the left to fill the specified width
print(txt.rjust(20, "*"))  # Right-justify the string within a specified width using a custom fill character
print(txt.ljust(20, "*"))  # Left-justify the string within a specified width using a custom fill character
print(txt.center(20, "*"))  # Center the string within a specified width using a custom fill character
print(txt.lstrip())  # Remove leading whitespace
print(txt.rstrip())  # Remove trailing whitespace
print(txt.strip())  # Remove leading and trailing whitespace
print(txt.replace(" ", ""))  # Remove all spaces from the string
print(txt.replace("l", "L"))  # Replace all occurrences of a specific character with another character
print(txt.replace("world", "there"))  # Replace all occurrences of a specific substring with another substring

print(txt.partition(" "))  # Split the string into a tuple around the first occurrence of a substring
print(txt.rpartition(" "))  # Split the string into a tuple around the last occurrence of a substring
print(txt.splitlines())  # Split the string into a list of lines
print(txt.expandtabs())  # Replace tab characters with spaces
print(txt.encode())  # Encode the string into bytes using the default encoding (UTF-8)
print(txt.decode())  # Decode the bytes back into a string using the default encoding (UTF-8)

print(txt.format(name="Alice"))  # Format the string using named placeholders

print(txt.format_map({"name": "Alice"}))  # Format the string using a dictionary mapping
print(txt.isnumeric())  # Check if all characters in the string are numeric

print(txt.isdecimal())  # Check if all characters in the string are decimal

print(txt.isalnum())  # Check if all characters in the string are alphanumeric
print(txt.isalpha())  # Check if all characters in the string are alphabetic
print(txt.islower())  # Check if all characters in the string are lowercase
print(txt.isupper())  # Check if all characters in the string are uppercase 

print(txt.istitle())  # Check if the string follows title case

concatenated = txt + " " + "Python"
print(concatenated)  # Concatenate the original string with another string
print(txt * 3)  # Repeat the original string multiple times
print("Python" in txt)  # Check if a substring exists within the string
print("Python" not in txt)  # Check if a substring does not exist within the string
print(txt.startswith("Hello"))  # Check if the string starts with a specific substring
print(txt.endswith("world"))  # Check if the string ends with a specific substring
print(txt.find("world"))  # Find the first occurrence of a substring and return its index
print(txt.rfind("world"))  # Find the last occurrence of a substring and return its index
print(txt.index("world"))  # Find the first occurrence of a substring and return its index (raises ValueError if not found)
print(txt.rindex("world"))  # Find the last occurrence of a substring and return its index (raises ValueError if not found)
print(txt.count("world"))  # Count the number of occurrences of a substring in the string
print(txt.startswith("Hello"))  # Check if the string starts with a specific substring
print(txt.endswith("world"))  # Check if the string ends with a specific substring
