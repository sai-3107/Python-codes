number = int(input("Enter a positive integer: "))

if number <= 0:
    print("Please enter a positive integer.")
else:
    temp = number
    digit_sum = 0
    digit_product = 1

    while temp > 0:
        digit = temp % 10
        digit_sum = digit_sum + digit
        digit_product = digit_product * digit
        temp = temp // 10

    print("Sum of digits =", digit_sum)
    print("Product of digits =", digit_product)
