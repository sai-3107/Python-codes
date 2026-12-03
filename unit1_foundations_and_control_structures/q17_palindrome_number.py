number = int(input("Enter a positive integer: "))

temp = number
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp = temp // 10

if reverse == number:
    print(number, "is a palindrome")
else:
    print(number, "is not a palindrome")
