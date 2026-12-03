file = open("student.txt", "w")

n = int(input("How many students do you want to enter? "))

for i in range(n):
    roll = input("Enter roll number: ")
    name = input("Enter name: ")
    marks = input("Enter marks: ")
    file.write(roll + "," + name + "," + marks + "\n")

file.close()

file = open("student.txt", "r")
print()
print("Complete file contents:")
print(file.read())
file.close()

file = open("student.txt", "a")

m = int(input("How many more students do you want to add? "))

for i in range(m):
    roll = input("Enter roll number: ")
    name = input("Enter name: ")
    marks = input("Enter marks: ")
    file.write(roll + "," + name + "," + marks + "\n")

file.close()

file = open("student.txt", "r")
print()
print("Reading line by line using readline():")
line = file.readline()
while line != "":
    print(line.strip())
    line = file.readline()
file.close()

file = open("student.txt", "r")
lines = file.readlines()
print()
print("All lines using readlines():")
for line in lines:
    print(line.strip())
print("Total records =", len(lines))
file.close()
