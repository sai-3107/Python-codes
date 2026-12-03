file = open("sample.txt", "w")
file.write("Python is easy\n")
file.write("File handling is useful\n")
file.write("Practice makes perfect\n")
file.close()

try:
    file = open("sample.txt", "r")
except FileNotFoundError:
    print("Error: File not found")
except PermissionError:
    print("Error: Permission denied")
else:
    print("File name:", file.name)
    print("File mode:", file.mode)

    print("First line using readline():", file.readline().strip())
    print("Current position using tell():", file.tell())

    remaining = file.readlines()
    print("Remaining lines using readlines():")
    for line in remaining:
        print(line.strip())

    file.seek(0)
    print("After seek(0), position =", file.tell())

    print("Complete file using read():")
    print(file.read())

    file.seek(7)
    print("After seek(7), next 7 characters:", file.read(7))

    file.close()
finally:
    print("First file operation finished")

print()

try:
    file = open("missing.txt", "r")
except FileNotFoundError:
    print("Error: missing.txt does not exist")
except PermissionError:
    print("Error: Permission denied")
else:
    print("File opened successfully")
    file.close()
finally:
    print("Second file operation finished")
