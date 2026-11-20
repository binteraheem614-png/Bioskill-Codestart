"""
BioSkillz CodeStart - Week 1 Tasks
Student: Iqra
File: Iqra_Week1_Task01.py

Run each section separately in VS Code.
For Q2 and Q3, the screenshot only gives the task descriptions, not the
original snippets/broken program. The examples below are practice examples.
If BioSkillz provided a separate task_01.py file, compare these sections
with that file before submitting.
"""

# ============================================================
# Q1. WARM-UP: PROFILE CARD (6 variables + value + data type)
# ============================================================

name = "Iqra"
degree = "Molecular Biology"
semester = 7
city = "Multan"
is_student = True
course = "Python Foundations"

print("\n===== Q1: PROFILE CARD =====")
print("Name:", name, "| Type:", type(name))
print("Degree:", degree, "| Type:", type(degree))
print("Semester:", semester, "| Type:", type(semester))
print("City:", city, "| Type:", type(city))
print("Is student:", is_student, "| Type:", type(is_student))
print("Course:", course, "| Type:", type(course))


# ============================================================
# Q2. PREDICT: GUESS THE OUTPUT, THEN RUN THIS SECTION
# First try to write the output in comments before running.
# ============================================================

print("\n===== Q2: PREDICT OUTPUT =====")

# Snippet 1
x = 10
y = 5
print(x + y)       # Expected output: 15
print(x > y)       # Expected output: True

# Snippet 2
word = "Bio"
print(word + "Skills")  # Expected output: BioSkills
print(len(word))        # Expected output: 3

# Snippet 3
number = "7"
print(type(number))     # Expected output: <class 'str'>
number = int(number)
print(number + 2)       # Expected output: 9


# ============================================================
# Q3. FIX: FIND AND FIX THE BUGS
# The corrected program is shown below.
# ============================================================

print("\n===== Q3: FIX THE BROKEN PROGRAM =====")

# Corrected version of a simple profile program:
student_name = "Iqra"       # Text must be inside quotation marks
student_semester = 7        # Integer: no quotation marks needed
print("Student:", student_name)
print("Semester:", student_semester)
print("Semester data type:", type(student_semester))

# Common bugs to remember:
# 1. Missing closing quote: name = "Iqra
# 2. Missing closing parenthesis: print(name
# 3. Wrong capitalization: Print(name) should be print(name)
# 4. Text without quotes: city = Multan should be city = "Multan"


# ============================================================
# Q4. APPLY: CALCULATOR (7 arithmetic results)
# ============================================================

print("\n===== Q4: TWO-NUMBER CALCULATOR =====")

# Change these two values to practise with other numbers.
a = 12
b = 5

print("First number:", a)
print("Second number:", b)
print("Addition (+):", a + b)
print("Subtraction (-):", a - b)
print("Multiplication (*):", a * b)

if b != 0:
    print("Division (/):", a / b)
    print("Floor division (//):", a // b)
    print("Modulus (%):", a % b)
else:
    print("Division, floor division and modulus are not possible when second number is zero.")

print("Exponent (**):", a ** b)


# ============================================================
# Q5. YOUR FIELD: MOLECULAR BIOLOGY - GC CONTENT CALCULATOR
# Uses input(), type casting (int/float), and arithmetic operators.
# Enter the total number of DNA bases and the number of G/C bases.
# ============================================================

print("\n===== Q5: DNA GC CONTENT CALCULATOR =====")

total_bases = int(input("Enter total number of DNA bases: "))
gc_bases = int(input("Enter total number of G and C bases: "))

if total_bases > 0 and 0 <= gc_bases <= total_bases:
    gc_percentage = (gc_bases / total_bases) * 100
    gc_percentage = float(gc_percentage)
    print("GC content:", gc_percentage, "%")
else:
    print("Please enter valid values: total bases must be above 0,")
    print("and G+C bases must be between 0 and total bases.")


# END OF WEEK 1 TASKS
