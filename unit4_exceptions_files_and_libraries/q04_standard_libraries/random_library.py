import random

low = int(input("Enter lower limit: "))
high = int(input("Enter upper limit: "))
print("Random integer =", random.randint(low, high))

fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]
print("Random element from list =", random.choice(fruits))

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
random.shuffle(numbers)
print("Shuffled list =", numbers)
