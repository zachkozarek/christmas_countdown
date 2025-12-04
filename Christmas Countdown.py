
from datetime import datetime

# Ask the user for the current day of the month
current_day = int(input("Enter today's day (1-31): "))

#Christmas is always on December 25
christmas_day = 25

# Calculate days left
days_left = christmas_day - current_day

if days_left > 0:
    print(f"There are {days_left} days until Christmas!")
elif days_left == 0:
    print("It's Christmas Today! Merry Christmas!")
else:
    print("Christmas already passed this year!")
