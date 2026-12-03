import datetime

now = datetime.datetime.now()
print("Current date and time =", now)
print("Day =", now.day)
print("Month =", now.month)
print("Year =", now.year)

d1 = input("Enter first date (YYYY-MM-DD): ")
d2 = input("Enter second date (YYYY-MM-DD): ")

date1 = datetime.datetime.strptime(d1, "%Y-%m-%d")
date2 = datetime.datetime.strptime(d2, "%Y-%m-%d")

difference = date2 - date1
print("Difference between the dates =", difference.days, "days")
