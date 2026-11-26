import sys

def calculate_result(name, marks):
    total = sum(marks)
    percentage = total / 5

    if all(mark >= 35 for mark in marks):
        result = "Pass"
    else:
        result = "Fail"

    if percentage > 60:
        eligibility = "Eligible"
    else:
        eligibility = "Ineligible"

    return total, percentage, result, eligibility


if __name__ == "__main__":
    name = sys.argv[1]
    marks = list(map(int, sys.argv[2:7]))

    total, percentage, result, eligibility = calculate_result(name, marks)

    print("Student Name:", name)
    print("Total Marks:", total)
    print("Percentage:", percentage, "%")
    print("Result:", result)
    print("Eligibility:", eligibility)