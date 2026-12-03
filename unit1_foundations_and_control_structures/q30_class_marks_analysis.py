n = int(input("Enter number of students: "))

total = 0
highest = 0
lowest = 100
passed = 0
failed = 0
above_75 = 0

for i in range(1, n + 1):
    marks = float(input("Enter marks of student " + str(i) + " (out of 100): "))
    total = total + marks

    if marks > highest:
        highest = marks
    if marks < lowest:
        lowest = marks

    if marks >= 40:
        passed = passed + 1
    else:
        failed = failed + 1

    if marks > 75:
        above_75 = above_75 + 1

average = total / n

print("Class average =", average)
print("Highest marks =", highest)
print("Lowest marks =", lowest)
print("Number of students passed =", passed)
print("Number of students failed =", failed)
print("Students scoring above 75% =", above_75)
