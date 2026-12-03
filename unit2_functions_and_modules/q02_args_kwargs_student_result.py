def student_result(name, *marks, **details):
    print("Student Name:", name)
    for key, value in details.items():
        print(key + ":", value)

    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)
    return total, average, highest


name = input("Enter student name: ")
roll = input("Enter roll number: ")
class_name = input("Enter class: ")
n = int(input("Enter number of subjects: "))

subjects = []
marks_list = []

for i in range(n):
    subject = input("Enter subject name: ")
    marks = float(input("Enter marks in " + subject + ": "))
    subjects.append(subject)
    marks_list.append(marks)

print()
total, average, highest = student_result(name, *marks_list,
                                         roll_number=roll, class_name=class_name)

print()
for i in range(n):
    print(f"{subjects[i]:<15}{marks_list[i]:>8}")

print()
print(f"Total Marks   : {total}")
print(f"Average Marks : {average:.2f}")
print(f"Highest Marks : {highest}")
