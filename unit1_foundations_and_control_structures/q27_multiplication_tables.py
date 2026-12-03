print("Multiplication Tables from 1 to 10")
print()

print("x", end="\t")
for j in range(1, 11):
    print(j, end="\t")
print()
print("-" * 88)

for i in range(1, 11):
    print(i, end="\t")
    for j in range(1, 11):
        print(i * j, end="\t")
    print()
