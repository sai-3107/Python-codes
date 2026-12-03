seconds = int(input("Enter time in seconds: "))

hours = seconds // 3600
remaining = seconds % 3600
minutes = remaining // 60
secs = remaining % 60

print(hours, "hours", minutes, "minutes", secs, "seconds")
