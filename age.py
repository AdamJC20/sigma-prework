import datetime as dt
from math import floor

#Get user input
input_year = int(input("Enter a year (YYYY): "))
input_month = int(input("Enter a month (MM): "))
input_day = int(input("Enter a day (DD): "))

#Assign current and past dates
input_date = dt.datetime(input_year, input_month, input_day, 0, 0, 0)
current_date = dt.datetime.now()

#Find the difference
difference = current_date - input_date

#Convert the difference to seconds, divide to find years, take floor, and print result
print("Age: " + str(floor(difference.total_seconds()/(60*60*24*365))))