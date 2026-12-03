employee = {"id": 101, "name": "Amit Patil", "department": "Sales", "salary": 30000}
print("Employee:", employee)

employee["email"] = "amit@example.com"
print("After adding email:", employee)

employee["salary"] = 35000
print("After updating salary:", employee)

del employee["email"]
print("After deleting email:", employee)

print("Keys:", employee.keys())
print("Values:", employee.values())
print("Items:", employee.items())

for key, value in employee.items():
    print(key, "->", value)

employees = {
    101: {"name": "Amit Patil", "department": "Sales", "salary": 35000},
    102: {"name": "Sneha Joshi", "department": "HR", "salary": 28000},
    103: {"name": "Rahul Desai", "department": "IT", "salary": 52000},
    104: {"name": "Pooja Kale", "department": "Finance", "salary": 46000}
}

emp_id = int(input("Enter employee ID to search: "))

if emp_id in employees:
    info = employees[emp_id]
    print("Name:", info["name"])
    print("Department:", info["department"])
    print("Salary:", info["salary"])
else:
    print("Employee not found")

limit = int(input("Enter salary limit: "))

high_earners = {eid: info for eid, info in employees.items() if info["salary"] > limit}

print("Employees earning above", limit, ":")
for eid, info in high_earners.items():
    print(eid, info["name"], info["salary"])
