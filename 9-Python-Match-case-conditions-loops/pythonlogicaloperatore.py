
# Python Logical Operators

x = 10
y = 5
z = 15

# and operator
if x > y and x < z:
    print("x is greater than y and less than z")

# or operator
if x > y or x > z:
    print("x is greater than y or x is greater than z")

# not operator
if not x == y:
    print("x is not equal to y")



#Combining and, or, and not:

age = 25
is_student = False
has_discount_code = True

if (age < 18 or age > 65) and not is_student or has_discount_code:
     print("Discount applies!")



# Using parentheses for complex conditions:

temperature = 25
is_raining = False
is_weekend = True

if (temperature > 20 and not is_raining) or is_weekend:
    print("Great day for outdoor activities!")


# pass vs Comments
#A comment is ignored by Python, but pass is an actual statement that gets executed (though it does nothing). You need pass where Python expects a statement, not just a comment.


score = 85

if score > 90:
    pass # This is excellent
print("Score processed")



value = 50

if value < 0:
    print("Negative value")
elif value == 0:
    pass # Zero case - no action needed
else:
    print("Positive value")


# pass with functions
def calculate_discount(price):
    pass # TODO: Implement discount logic

