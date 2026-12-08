import datetime

x = datetime.datetime.now()
print(x)

print(x.year)
print(x.strftime("%A"))
print(x.strftime("%B"))
print(x.strftime("%d"))
print(x.strftime("%Y"))
print(x.strftime("%H"))
print(x.strftime("%M"))


print(x.strftime("%S"))
print(x.strftime("%f"))
print(x.strftime("%p"))
print(x.strftime("%Z"))

# create aa date object

my_date = datetime.date(2024, 6, 15)
print(my_date)

print(my_date.year)
print(my_date.month)
print(my_date.day)

# create a time object
my_time = datetime.time(14, 30, 45)
print(my_time)

print(my_time.hour)
print(my_time.minute)
print(my_time.second)

# create a datetime object
my_datetime = datetime.datetime(2024, 6, 15, 14, 30, 45)
print(my_datetime)

print(my_datetime.year)
print(my_datetime.month)
print(my_datetime.day)
print(my_datetime.hour)
print(my_datetime.minute)
print(my_datetime.second)



# The strftime() Method

import datetime

x = datetime.datetime(2018, 6, 1)

print(x.strftime("%B"))