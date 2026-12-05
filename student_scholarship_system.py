"""
Student Scholarship Eligibility System
Evaluates a student's scholarship eligibility using marks, attendance,
and monthly family income.
"""


def get_non_empty_name(prompt):
    """Ask until the user enters a name containing non-whitespace characters."""
    while True:
        name = input(prompt).strip()
        if name:
            return name
        print("Invalid name. Please enter a name; it cannot be empty.")


def get_percentage(prompt):
    """Read and validate a percentage between 0 and 100, inclusive."""
    while True:
        try:
            value = float(input(prompt))
            if 0 <= value <= 100:
                return value
            print("Invalid percentage. Enter a value from 0 to 100.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def get_non_negative_income(prompt):
    """Read and validate a non-negative monthly family income."""
    while True:
        try:
            income = float(input(prompt))
            if income >= 0:
                return income
            print("Income cannot be negative. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a numeric amount.")


def evaluate_scholarship(marks, attendance, income):
    """Return eligibility, scholarship category, and any rejection reasons."""
    reasons = []

    if marks < 80:
        reasons.append("Marks are below the required 80%.")
    if attendance < 85:
        reasons.append("Attendance is below the required 85%.")
    if income > 50000:
        reasons.append("Monthly family income exceeds Rs. 50,000.")

    if reasons:
        return False, "Not Eligible", reasons

    if marks >= 90:
        return True, "Full Scholarship", []
    return True, "Partial Scholarship", []


def main():
    """Collect student details and print the scholarship evaluation report."""
    print("=" * 55)
    print("       STUDENT SCHOLARSHIP ELIGIBILITY SYSTEM")
    print("=" * 55)

    student_name = get_non_empty_name("Enter student name: ")
    marks = get_percentage("Enter marks percentage: ")
    attendance = get_percentage("Enter attendance percentage: ")
    income = get_non_negative_income("Enter monthly family income (PKR): ")

    eligible, category, reasons = evaluate_scholarship(
        marks, attendance, income
    )

    print("\n" + "=" * 55)
    print("             SCHOLARSHIP EVALUATION REPORT")
    print("=" * 55)
    print(f"Student Name          : {student_name}")
    print(f"Marks                 : {marks:.2f}%")
    print(f"Attendance            : {attendance:.2f}%")
    print(f"Monthly Family Income : Rs. {income:,.2f}")
    print("-" * 55)
    print(f"Eligibility Status    : {category}")

    if eligible:
        print(f"Scholarship Award     : {category}")
        print("Evaluation            : All eligibility criteria are met.")
    else:
        print("Scholarship Award     : None")
        print("Reason(s) for rejection:")
        for reason in reasons:
            print(f"- {reason}")

    print("=" * 55)


if __name__ == "__main__":
    main()
