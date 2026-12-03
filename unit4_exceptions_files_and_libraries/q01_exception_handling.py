try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b
except ZeroDivisionError:
    print("Error: Cannot divide by zero")
except ValueError:
    print("Error: Please enter valid numbers")
else:
    print("Result =", result)
finally:
    print("Division part finished")

print()

numbers = [10, 20, 30]

try:
    index = int(input("Enter list index (0 to 2): "))
    print("Value =", numbers[index])
except IndexError:
    print("Error: Invalid list index")
except ValueError:
    print("Error: Please enter a valid number")
else:
    print("List access completed without any error")
finally:
    print("List part finished")

print()

try:
    age = int(input("Enter your age: "))
    if age < 18:
        raise Exception("Age must be 18 or above")
    print("You are eligible")
except ValueError:
    print("Error: Please enter a valid age")
except Exception as e:
    print("Error:", e)
finally:
    print("Age check finished")
