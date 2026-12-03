start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))

count = 0

print("Prime numbers between", start, "and", end, "are:")

for number in range(start, end + 1):
    if number > 1:
        is_prime = True
        for i in range(2, number):
            if number % i == 0:
                is_prime = False
                break
        if is_prime:
            print(number, end=" ")
            count = count + 1

print()
print("Total prime numbers found =", count)
