while True:
    print()
    print("----- MENU -----")
    print("1. Prime")
    print("2. Palindrome")
    print("3. Armstrong")
    print("4. Factorial")
    print("5. Fibonacci Series")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        number = int(input("Enter a number: "))
        is_prime = True
        if number < 2:
            is_prime = False
        else:
            for i in range(2, number):
                if number % i == 0:
                    is_prime = False
                    break
        if is_prime:
            print(number, "is a prime number")
        else:
            print(number, "is not a prime number")

    elif choice == 2:
        number = int(input("Enter a number: "))
        temp = number
        reverse = 0
        while temp > 0:
            reverse = reverse * 10 + temp % 10
            temp = temp // 10
        if reverse == number:
            print(number, "is a palindrome")
        else:
            print(number, "is not a palindrome")

    elif choice == 3:
        number = int(input("Enter a number: "))
        temp = number
        digits = 0
        while temp > 0:
            digits = digits + 1
            temp = temp // 10
        temp = number
        total = 0
        while temp > 0:
            total = total + (temp % 10) ** digits
            temp = temp // 10
        if total == number:
            print(number, "is an Armstrong number")
        else:
            print(number, "is not an Armstrong number")

    elif choice == 4:
        number = int(input("Enter a number: "))
        if number < 0:
            print("Factorial is not defined for negative numbers")
        else:
            fact = 1
            for i in range(1, number + 1):
                fact = fact * i
            print("Factorial of", number, "=", fact)

    elif choice == 5:
        n = int(input("Enter number of terms: "))
        a = 0
        b = 1
        print("Fibonacci series:")
        for i in range(n):
            print(a, end=" ")
            c = a + b
            a = b
            b = c
        print()

    elif choice == 6:
        print("Thank you! Program ended.")
        break

    else:
        print("Invalid choice. Please try again.")
