age = int(input("Enter age: "))
income = float(input("Enter monthly income: "))
credit_score = int(input("Enter credit score: "))

if age >= 21 and age <= 60 and income >= 25000 and credit_score >= 700:
    print("The person is eligible for a loan.")
else:
    print("The person is not eligible for a loan.")
    if age < 21 or age > 60:
        print("Reason: Age must be between 21 and 60.")
    if income < 25000:
        print("Reason: Monthly income must be at least 25000.")
    if credit_score < 700:
        print("Reason: Credit score must be at least 700.")
