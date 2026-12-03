a = float(input("Enter side 1: "))
b = float(input("Enter side 2: "))
c = float(input("Enter side 3: "))

if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
    print("The sides form a valid triangle.")
    if a == b and b == c:
        print("It is an Equilateral triangle.")
    elif a == b or b == c or a == c:
        print("It is an Isosceles triangle.")
    else:
        print("It is a Scalene triangle.")
else:
    print("The sides do not form a valid triangle.")
