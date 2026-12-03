import sys

if len(sys.argv) != 4:
    print("Usage: python program.py number1 number2 operator")
    print("Example: python program.py 10 5 +")
else:
    num1 = float(sys.argv[1])
    num2 = float(sys.argv[2])
    operator = sys.argv[3]

    if operator == "+":
        print("Result =", num1 + num2)
    elif operator == "-":
        print("Result =", num1 - num2)
    elif operator == "*":
        print("Result =", num1 * num2)
    elif operator == "/":
        if num2 == 0:
            print("Error: Cannot divide by zero")
        else:
            print("Result =", num1 / num2)
    else:
        print("Invalid operator. Use +, -, * or /")
