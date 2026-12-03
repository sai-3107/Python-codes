def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Division by zero is not possible"
    return a / b


def calculate(a, b, operation="add"):
    if operation == "add":
        return add(a, b)
    elif operation == "subtract":
        return subtract(a, b)
    elif operation == "multiply":
        return multiply(a, b)
    elif operation == "divide":
        return divide(a, b)
    else:
        return "Invalid operation"


x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

print("Addition =", add(x, y))
print("Subtraction =", subtract(a=x, b=y))
print("Multiplication =", multiply(b=y, a=x))
print("Division =", divide(x, b=y))

print("Default operation =", calculate(x, y))
print("Multiply using calculate =", calculate(x, y, operation="multiply"))
