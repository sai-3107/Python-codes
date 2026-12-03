number = int(input("Enter a positive integer: "))

if number <= 0:
    print("Please enter a positive integer.")
else:
    temp = number
    count = 0
    largest = 0
    smallest = 9

    while temp > 0:
        digit = temp % 10
        count = count + 1
        if digit > largest:
            largest = digit
        if digit < smallest:
            smallest = digit
        temp = temp // 10

    print("Number of digits =", count)
    print("Largest digit =", largest)
    print("Smallest digit =", smallest)
