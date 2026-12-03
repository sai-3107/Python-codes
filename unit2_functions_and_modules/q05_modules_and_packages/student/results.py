def calculate_result(m1, m2, m3):
    total = m1 + m2 + m3
    percentage = total / 3

    if percentage >= 40:
        status = "Pass"
    else:
        status = "Fail"

    return total, percentage, status


def show_result(name, m1, m2, m3):
    total, percentage, status = calculate_result(m1, m2, m3)
    print("Result of", name)
    print("Total      :", total)
    print("Percentage :", percentage)
    print("Status     :", status)
