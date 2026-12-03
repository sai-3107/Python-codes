total = 0
for i in range(1, 6):
    marks = float(input("Enter marks of subject " + str(i) + " (out of 100): "))
    total = total + marks

average = total / 5
percentage = (total / 500) * 100

print("Total Marks =", total)
print("Average Marks =", average)
print("Percentage =", percentage, "%")
