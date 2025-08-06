# Lesson 17: Working with Time
# Python can work with dates and times!

import datetime

# Getting current date and time
now = datetime.datetime.now()
print("Current date and time:", now)
print("Just the date:", now.date())
print("Just the time:", now.time())

# Getting specific parts
print("Year:", now.year)
print("Month:", now.month)
print("Day:", now.day)
print("Hour:", now.hour)

# Creating specific dates
birthday = datetime.date(2015, 12, 25)  # Year, month, day
print("Birthday:", birthday)

# Calculating time differences
today = datetime.date.today()
days_since_birthday = today - birthday
print("Days since birthday:", days_since_birthday.days)

# Formatting dates nicely
formatted_date = now.strftime("%B %d, %Y")
print("Formatted date:", formatted_date)

# EXERCISE:
# 1. Print today's date in a nice format
# 2. Create a date for your birthday
# 3. Calculate how many days until your next birthday