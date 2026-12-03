subtotal = 0

for i in range(1, 4):
    price = float(input("Enter price of product " + str(i) + ": "))
    quantity = int(input("Enter quantity of product " + str(i) + ": "))
    subtotal = subtotal + price * quantity

if subtotal > 5000:
    discount = subtotal * 0.10
else:
    discount = subtotal * 0.05

amount_after_discount = subtotal - discount
gst = amount_after_discount * 0.18
final_amount = amount_after_discount + gst

print("Subtotal =", subtotal)
print("Discount =", discount)
print("GST (18%) =", gst)
print("Final Payable Amount =", final_amount)
