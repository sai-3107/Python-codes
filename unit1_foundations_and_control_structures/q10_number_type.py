number = int(input("Enter an integer: "))

if number == 0:
    print("The number is Zero")
else:
    if number > 0:
        print("The number is Positive")
    else:
        print("The number is Negative")

    if number % 2 == 0:
        print("The number is Even")
    else:
        print("The number is Odd")
