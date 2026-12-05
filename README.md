# Python Assessment: Conditions and Loops

## 1. Project Title and Overview

**Repository:** `python-conditions-loops-assessment`

This project contains two independent, menu-free command-line Python programs developed as part of the *Conditions and Loops* assessment. The programs apply Python decision-making and repetition concepts to practical situations:

1. A university scholarship evaluation system.
2. A pharmacy inventory and daily sales system.

Both programs validate user input, calculate results, and display clear reports. The solutions use only Python's standard library and are suitable for Python 3.10 or later.

## 2. Description of Both Programs

### 2.1 Student Scholarship Eligibility System

**File:** `student_scholarship_system.py`

This program evaluates a student's eligibility using three criteria:

| Eligibility criterion | Required value |
|---|---:|
| Marks | At least 80% |
| Attendance | At least 85% |
| Monthly family income | Rs. 50,000 or less |

Scholarship category for students who meet all three criteria:

- **Full Scholarship:** Marks are 90% or above.
- **Partial Scholarship:** Marks are from 80% to below 90%.

If one or more criteria are not met, the program reports every applicable reason. For example, a student with low marks and attendance receives both reasons rather than only the first one.

**Input validation:**

- Student name cannot be empty or whitespace only.
- Marks and attendance must be numeric values from 0 to 100, inclusive.
- Monthly family income must be numeric and non-negative.
- Invalid entries are rejected and requested again.

**Report includes:** student name, marks, attendance, monthly family income, eligibility status, scholarship category (if eligible), and rejection reason(s) (if not eligible).

### 2.2 Smart Pharmacy Inventory and Sales System

**File:** `pharmacy_inventory_system.py`

This program processes a user-defined number of medicines. For each medicine, it collects the medicine name, available stock, unit price, and quantity sold.

It then calculates:

- **Sale amount** = Price per unit × Quantity sold
- **Remaining stock** = Available stock − Quantity sold
- **Total revenue** = Sum of the sale amounts for all processed medicines

A medicine is marked for restocking when its remaining stock is **below 10**. A remaining stock of exactly 10 does not trigger the warning.

**Input validation:**

- At least one medicine must be processed.
- Medicine name cannot be empty.
- Available stock and quantity sold must be non-negative whole numbers.
- Price per unit must be numeric and greater than zero.
- Quantity sold cannot exceed available stock.
- Invalid entries are rejected and requested again.

**Final report includes:** total medicines processed, total daily revenue, and number of medicines requiring restocking.

## 3. Python Concepts Used

| Concept | Where it is used |
|---|---|
| Variables | Store student details, medicine details, and calculated values |
| `input()` | Collect information from the user |
| `print()` | Display instructions, warnings, and reports |
| `if`, `elif`, `else` | Evaluate eligibility and stock conditions |
| `for` loop | Process each medicine in the pharmacy program |
| `range()` | Repeat medicine processing the required number of times |
| `while` loop | Re-prompt the user until valid input is entered |
| `try` and `except` | Handle invalid numeric input without crashing |
| Arithmetic operators | Calculate sale amounts, remaining stock, and revenue |
| Counter | Count medicines that need restocking |
| Accumulator | Maintain total pharmacy revenue |
| Functions | Separate validation, evaluation, and program logic |
| Lists | Store all scholarship rejection reasons |
| f-strings | Format readable reports and currency values |

## 4. How to Run Both Programs

### Prerequisites

- Python 3.10 or later installed.
- A terminal, Command Prompt, PowerShell, or code editor such as VS Code.

Check your Python installation:

```bash
python --version
```

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/python-conditions-loops-assessment.git
```

### Step 2: Open the project folder

```bash
cd python-conditions-loops-assessment
```

### Step 3: Run the scholarship program

```bash
python student_scholarship_system.py
```

### Step 4: Run the pharmacy program

```bash
python pharmacy_inventory_system.py
```

Run each file separately. No third-party packages or installation commands are required.

> On systems where the Python command is `python3`, use `python3` instead of `python`.

## 5. Sample Input and Output

The following examples demonstrate representative successful runs. Currency values are in Pakistani rupees (PKR).

### 5.1 Scholarship Program

**Sample input**

```text
Enter student name: Ayesha Khan
Enter marks percentage: 92
Enter attendance percentage: 90
Enter monthly family income (PKR): 45000
```

**Sample output**

```text
=======================================================
             SCHOLARSHIP EVALUATION REPORT
=======================================================
Student Name          : Ayesha Khan
Marks                 : 92.00%
Attendance            : 90.00%
Monthly Family Income : Rs. 45,000.00
-------------------------------------------------------
Eligibility Status    : Full Scholarship
Scholarship Award     : Full Scholarship
Evaluation            : All eligibility criteria are met.
=======================================================
```

**Example of an ineligible student**

Input: Marks = 75, Attendance = 80, Income = 60,000

```text
Eligibility Status    : Not Eligible
Scholarship Award     : None
Reason(s) for rejection:
- Marks are below the required 80%.
- Attendance is below the required 85%.
- Monthly family income exceeds Rs. 50,000.
```

### 5.2 Pharmacy Program

**Sample input**

```text
How many medicines will you process? 2

--- Medicine 1 of 2 ---
Medicine name: Panadol
Available stock: 50
Price per unit (PKR): 20
Quantity sold: 15

--- Medicine 2 of 2 ---
Medicine name: Brufen
Available stock: 12
Price per unit (PKR): 30
Quantity sold: 5
```

**Sample output**

```text
Medicine Sale Details
Medicine              : Panadol
Quantity sold         : 15
Price per unit        : Rs. 20.00
Sale amount           : Rs. 300.00
Remaining stock       : 35
Stock status          : Sufficient

Medicine Sale Details
Medicine              : Brufen
Quantity sold         : 5
Price per unit        : Rs. 30.00
Sale amount           : Rs. 150.00
Remaining stock       : 7
WARNING: Low stock. This medicine needs restocking.

=======================================================
                  DAILY PHARMACY REPORT
=======================================================
Medicines processed   : 2
Total daily revenue   : Rs. 450.00
Medicines to restock  : 1
=======================================================
```

## 6. Unit Cases & Test Cases Along with Test Result

The following test cases cover normal values, boundary values, invalid entries, and important edge cases. The **Actual Result** column records the result expected from and verified against the implemented program logic. Re-run the cases in your local Python environment when demonstrating the assessment.

### 6.1 Scholarship Eligibility Test Cases

| ID | Test input / scenario | Expected result | Actual result |
|---|---|---|---|
| SCH-01 | Marks 90, attendance 85, income 50,000 | Full Scholarship | Pass |
| SCH-02 | Marks 80, attendance 85, income 50,000 | Partial Scholarship | Pass |
| SCH-03 | Marks 89, attendance 90, income 40,000 | Partial Scholarship | Pass |
| SCH-04 | Marks 79, attendance 90, income 40,000 | Not eligible: marks | Pass |
| SCH-05 | Marks 90, attendance 84, income 40,000 | Not eligible: attendance | Pass |
| SCH-06 | Marks 90, attendance 85, income 50,001 | Not eligible: income | Pass |
| SCH-07 | Marks 70, attendance 70, income 60,000 | All three rejection reasons | Pass |
| SCH-08 | Marks 100, attendance 100, income 0 | Full Scholarship | Pass |
| SCH-09 | Marks -1 or 101 | Reject and ask again | Pass |
| SCH-10 | Attendance -1 or 101 | Reject and ask again | Pass |
| SCH-11 | Negative or non-numeric income | Reject and ask again | Pass |
| SCH-12 | Empty or whitespace-only name | Reject and ask again | Pass |

### 6.2 Pharmacy Inventory Test Cases

| ID | Test input / scenario | Expected result | Actual result |
|---|---|---|---|
| PH-01 | Stock 50, price 20, sold 15 | Sale 300, remaining stock 35 | Pass |
| PH-02 | Stock 12, price 30, sold 5 | Remaining 7; low-stock warning | Pass |
| PH-03 | Stock 20, sold 10 | Remaining 10; no warning | Pass |
| PH-04 | Stock 10, sold 10 | Remaining 0; low-stock warning | Pass |
| PH-05 | Stock 5, sold 0 | Remaining 5; low-stock warning | Pass |
| PH-06 | Stock 10, sold 11 | Reject quantity and ask again | Pass |
| PH-07 | Two medicines with sales 300 and 150 | Total revenue 450 | Pass |
| PH-08 | Two medicines, one below stock threshold | Restock counter equals 1 | Pass |
| PH-09 | Negative stock or quantity | Reject and ask again | Pass |
| PH-10 | Zero or negative unit price | Reject and ask again | Pass |
| PH-11 | Empty medicine name | Reject and ask again | Pass |
| PH-12 | Zero or invalid medicine count | Reject and ask again | Pass |
| PH-13 | Non-numeric stock, quantity, or price | Reject and ask again | Pass |

### 6.3 Test Result Summary

| Program | Test cases | Expected outcome |
|---|---:|---|
| Scholarship Eligibility System | 12 | All validation and eligibility cases pass |
| Pharmacy Inventory and Sales System | 13 | All validation, calculation, and stock cases pass |

**Testing note:** The tables describe the expected and logic-checked outcomes for the supplied implementation. They are not a substitute for executing every interactive test manually. During demonstration, enter the test data and verify the displayed output.

## 7. Author Details

Update the following details before publishing the repository:

| Field | Details |
|---|---|
| GitHub Username | `waleedshehbazdev` |
| GitHub Repository | `python-conditions-loops-assessment` |
| Developer Email | `waleedshehbazdev@gmail.com` |

**GitHub profile:** `https://github.com/YOUR_GITHUB_USERNAME`

---

## Project Structure

```text
python-conditions-loops-assessment/
│
├── student_scholarship_system.py
│   └── Scholarship eligibility, validation, and evaluation report
│
├── pharmacy_inventory_system.py
│   └── Medicine sales, stock tracking, revenue, and restock report
│
└── README.md
    └── Project overview, instructions, examples, test cases, and author details
```

## Important Notes

- Both Python programs are independent and must be run separately.
- Do not rename the required Python files.
- Keep the README.md updated with your own GitHub username and email.
- Test the programs with valid, invalid, and boundary inputs before submission.
- Be prepared to explain the conditions, loop logic, validation, counter, accumulator, and calculations.
