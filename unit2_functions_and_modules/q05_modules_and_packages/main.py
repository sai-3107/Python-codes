import arithmetic
from arithmetic import multiply, divide
import student
from student import details, results

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition =", arithmetic.add(a, b))
print("Subtraction =", arithmetic.subtract(a, b))
print("Multiplication =", multiply(a, b))
print("Division =", divide(a, b))

name = input("Enter student name: ")
roll_no = int(input("Enter roll number: "))
course = input("Enter course: ")
m1 = int(input("Enter marks 1: "))
m2 = int(input("Enter marks 2: "))
m3 = int(input("Enter marks 3: "))

details.show_details(name, roll_no, course)
results.show_result(name, m1, m2, m3)

student.show_details(name, roll_no, course)
student.show_result(name, m1, m2, m3)
