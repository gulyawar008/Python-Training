# if statement
a = 33
b = 200
if b > a:
    print("b is greater than a")

number = 15
if number > 0:
    print("The number is positive")



# If statement, without indentation (will raise an error):


age = 20
if age >= 18:
    print("You are an adult")
    print("You can vote")
    print("You have full legal rights")


# using varaibel in condn

is_logged_in = True
if is_logged_in:
    print("Welcome back!")

    #Zero (0), empty strings (""), None, and empty collections are treated as False. Everything else is treated as True.

#This includes positive numbers (5), negative numbers (-3), and any non-empty string (even "False" is treated as True because it's a non-empty string).



# elif

score = 75

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")

    # use elif when you have multiple mutually exclusive conditions to check. 


day = 3

if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
elif day == 6:
    print("Saturday")
elif day == 7:
    print("Sunday")


# else 

a = 200
b = 33
if b > a:
    print("b is greater than a")
else:
    print("b is not greater than a")


number = 7

if number % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")



temperature = 22

if temperature > 30:
    print("It's hot outside!")
elif temperature > 20:
    print("It's warm outside")
elif temperature > 10:
    print("It's cool outside")
else:
    print("It's cold outside!")



username = "Emil"

if len(username) > 0:
    print(f"Welcome, {username}!")
else:
    print("Error: Username cannot be empty")