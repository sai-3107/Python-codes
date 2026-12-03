basic = float(input("Enter basic salary: "))

da = basic * 0.20
hra = basic * 0.10
gross = basic + da + hra
tax = gross * 0.10
net = gross - tax

print("DA =", da)
print("HRA =", hra)
print("Gross Salary =", gross)
print("Tax Deduction =", tax)
print("Net Salary =", net)
