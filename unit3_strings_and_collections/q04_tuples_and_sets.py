rolls = (101, 102, 103, 104, 105)
print("Roll numbers:", rolls)

for roll in rolls:
    print(roll)

print("First element:", rolls[0])
print("Last element:", rolls[-1])
print("Slice [1:4]:", rolls[1:4])

more_rolls = (106, 107)
print("Concatenation:", rolls + more_rolls)

course1 = {101, 102, 103, 104, 105}
course2 = {104, 105, 106, 107}

print("Course 1:", course1)
print("Course 2:", course2)
print("Union:", course1.union(course2))
print("Intersection:", course1.intersection(course2))
print("Difference:", course1.difference(course2))
print("Symmetric difference:", course1.symmetric_difference(course2))

small = {101, 102}
print("Is small a subset of course1?", small.issubset(course1))
print("Is course1 a superset of small?", course1.issuperset(small))

course1.add(110)
print("After adding 110:", course1)

course1.remove(101)
print("After removing 101:", course1)

start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))

squares = {x * x for x in range(start, end + 1) if x % 2 == 0}
print("Squares of even numbers:", squares)
