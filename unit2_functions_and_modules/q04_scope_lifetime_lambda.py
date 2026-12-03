x = 100


def show_global():
    print("Inside show_global(), global x =", x)


def show_local():
    y = 50
    print("Inside show_local(), local y =", y)


def same_name():
    x = 5
    print("Inside same_name(), local x =", x)


def change_global():
    global x
    x = x + 10
    print("Inside change_global(), global x changed to", x)


print("Global variable x =", x)
show_global()
show_local()
same_name()
print("After same_name(), global x is still", x)
change_global()
print("After change_global(), global x =", x)

try:
    print(y)
except NameError:
    print("Local variable y does not exist outside show_local()")

print("Global x lives until the program ends")
print("Local y lived only while show_local() was running")

square = lambda n: n * n
cube = lambda n: n ** 3
maximum = lambda a, b: a if a > b else b
addition = lambda a, b: a + b

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Square of", num1, "=", square(num1))
print("Cube of", num1, "=", cube(num1))
print("Maximum of two numbers =", maximum(num1, num2))
print("Addition of two numbers =", addition(num1, num2))
