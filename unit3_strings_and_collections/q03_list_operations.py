n = int(input("Enter how many numbers: "))
numbers = []

for i in range(n):
    value = int(input("Enter number " + str(i + 1) + ": "))
    numbers.append(value)

print("List:", numbers)

position = int(input("Enter position to insert at: "))
value = int(input("Enter value to insert: "))
numbers.insert(position, value)
print("After insert():", numbers)

value = int(input("Enter value to remove: "))
if value in numbers:
    numbers.remove(value)
    print("After remove():", numbers)
else:
    print(value, "is not in the list")

position = int(input("Enter position to pop: "))
if position >= 0 and position < len(numbers):
    removed = numbers.pop(position)
    print("Popped element:", removed)
    print("After pop():", numbers)
else:
    print("Invalid position")

numbers.append(50)
print("After append(50):", numbers)

numbers.extend([60, 70])
print("After extend([60, 70]):", numbers)

numbers.sort()
print("Ascending order:", numbers)

numbers.sort(reverse=True)
print("Descending order:", numbers)

numbers.reverse()
print("After reverse():", numbers)

print("Maximum =", max(numbers))
print("Minimum =", min(numbers))
print("Sum =", sum(numbers))

other = [1, 2, 3]
print("Concatenation:", numbers + other)
print("Repetition:", other * 3)
print("First element:", numbers[0])
print("Last element:", numbers[-1])
print("Is 50 in the list?", 50 in numbers)
print("Is 1000 not in the list?", 1000 not in numbers)

even_numbers = [x for x in numbers if x % 2 == 0]
odd_numbers = [x for x in numbers if x % 2 != 0]
squares = [x * x for x in numbers]

print("Even numbers:", even_numbers)
print("Odd numbers:", odd_numbers)
print("Squares:", squares)
