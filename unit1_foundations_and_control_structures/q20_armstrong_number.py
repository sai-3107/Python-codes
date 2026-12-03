number = int(input("Enter an integer: "))

temp = number
digits = 0

while temp > 0:
    digits = digits + 1
    temp = temp // 10

temp = number
total = 0

while temp > 0:
    digit = temp % 10
    total = total + digit ** digits
    temp = temp // 10

if total == number:
    print(number, "is an Armstrong number")
else:
    print(number, "is not an Armstrong number")
