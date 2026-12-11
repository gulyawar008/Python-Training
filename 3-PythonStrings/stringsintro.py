print("Hello")
print('Hello')

a = "John"
b = "Bob"
print(a, b)


# Quotes inside quotes
print("It's alright")
print("He is called 'Johnny'")
print('He is called "Johnny"')


msg2 = "hello, how \
are you \
what about your bike"

print(msg2)


# Multiline Strings

c = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print(c)

d = '''This is a multiline
string using single quotes.'''

print(d)

# Accessing characters in a string
a = "Hello, World!"

print(a[-1])  # Accessing the last character
print(a[0])   # Accessing the first character
print(a[:5])  # Accessing the first five characters
print(a[7:])  # Accessing characters from index 7 to the end
print(a[-6:-1])  # Accessing characters using negative indices
print(a[-6:])    # Accessing characters from the sixth last to the end


# Loop through the letters in the word "banana":

for x in "banana":
    print(x)

#String length

a = "Hello, World!"
print(len(a))


#Check string

txt = "The best things in life are free!"
print("free" in txt)
print("expensive" not in txt)

txt = "The best things in life are free!"
if "free" in txt:
    print("Yes, 'free' is present.")

txt = "The best things in life are free!"
if "expensive" not in txt:
    print("No, 'expensive' is NOT present.")
