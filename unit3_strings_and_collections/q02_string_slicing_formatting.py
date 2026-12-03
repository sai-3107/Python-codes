full_name = input("Enter full name (first name and last name): ")
email = input("Enter email address: ")
mobile = input("Enter mobile number: ")

first_name = full_name[:full_name.find(" ")]
last_name = full_name[full_name.rfind(" ") + 1:]
reversed_name = full_name[::-1]

at = email.find("@")
username = email[:at]
domain = email[at + 1:]

last_four = mobile[-4:]

print()
print("First name:", first_name)
print("Last name:", last_name)
print("Reversed name:", reversed_name)
print("Username:", username)
print("Domain:", domain)
print("Last four digits:", last_four)

print()
print(f"Name   : {full_name}")
print("Email  : {}".format(email))
print("Mobile : %s" % mobile)

print()
print("First character (index 0) :", full_name[0])
print("Last character (index -1) :", full_name[-1])
print("Second last character (index -2) :", full_name[-2])
