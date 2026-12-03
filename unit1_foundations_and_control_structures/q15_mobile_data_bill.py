data = float(input("Enter data usage in GB: "))

if data <= 5:
    bill = 199
elif data <= 15:
    bill = 199 + (data - 5) * 20
else:
    bill = 199 + 10 * 20 + (data - 15) * 30

print("Data used =", data, "GB")
print("Total bill = Rs.", bill)
