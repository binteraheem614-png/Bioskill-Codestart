# ============================================================
# BioSkillz CodeStart — Python Foundations | Batch 01
# COMBINED TASK 05 + TASK 06
# Dictionaries & Sets (Session 05) + Functions & Libraries (Session 06)
# ============================================================
#
# Name            : Iqra Raheem
# GitHub username : binteraheem614-png
# Date            : 08-12-2026
#
# One combined Python file containing all solutions for Task 05 and Task 06.
# Run in VS Code or Google Colab. It asks for input in several sections.
# If marks.csv is missing, the sample CSV from the assignment is created.
# pandas is optional and is used only for the bonus check.
# ============================================================

# ############################################################
# TASK 05: DICTIONARIES & SETS (SESSION 05)
# ############################################################

print("\n" + "=" * 60)
print("TASK 05: DICTIONARIES & SETS")
print("=" * 60)

# PART A — Exercise 1: Predict the output
print("\nTASK 05 — Exercise 1")

# 1) Prediction: 2
d = {"a": 1, "b": 2}
print(d["b"])

# 2) Prediction: 0
d = {"a": 1}
print(d.get("z", 0))

# 3) Prediction: {'x': 9}
d = {"x": 5}
d["x"] = 9
print(d)

# 4) Prediction: 1 (duplicate dictionary keys are overwritten)
print(len({"a": 1, "a": 2}))

# 5) Prediction: 3 (sets keep only unique values)
print(len({1, 2, 2, 3}))

# 6) Prediction: [1, 2, 3] (union combines unique values)
print(sorted({1, 2} | {2, 3}))


# PART A — Exercise 2: Find and fix 4 bugs
print("\nTASK 05 — Exercise 2: Fixed program")

marks = {"Ali": 72, "Sara": 95}
print(marks["Ali"])  # Fix 1: Dictionary keys are case-sensitive.
marks["Omar"] = 64   # Fix 2: Add a key/value with assignment; dict has no append().
for name, m in marks.items():  # Fix 3: Use .items() to get each key and value.
    print(name, m)
seen = set()         # Fix 4: Use set(), not {}, because {} creates a dictionary.
seen.add(5)
print("Seen set:", seen)


# PART A — Exercise 3: Word frequency counter
print("\nTASK 05 — Exercise 3: Word frequency counter")
sentence = input("Enter a sentence for word counting: ").lower()
words = sentence.split()
word_counts = {}
for word in words:
    word_counts[word] = word_counts.get(word, 0) + 1
for word, frequency in word_counts.items():
    print(f"{word}: {frequency}")
unique_words = set(words)
print("Unique words:", len(unique_words))
if word_counts:
    most_common_word = max(word_counts, key=word_counts.get)
    print("Most common word:", most_common_word,
          f"({word_counts[most_common_word]} times)")
else:
    print("No words were entered.")


# PART B — Task 1: Student dictionary
print("\nTASK 05 — Task 1: Student dictionary")
students = {"Ali": 72, "Sara": 95, "Omar": 64, "Hina": 88, "Zain": 76}
students["Ayesha"] = 91  # Add a sixth student.
students["Omar"] = 69    # Update Omar's marks.
del students["Zain"]     # Delete one student.
print("Student marks:")
for student, mark in students.items():
    print(f"{student}: {mark}")
topper_name = max(students, key=students.get)
topper_marks = students[topper_name]
class_average = sum(students.values()) / len(students)
print(f"Topper: {topper_name} ({topper_marks})")
print(f"Average: {class_average:.2f}")


# PART B — Task 2: Predict the output
print("\nTASK 05 — Task 2: Predict the output")

# 1) Prediction: ['a', 'b']
d = {"a": 1, "b": 2}
print(list(d.keys()))

# 2) Prediction: {'a': 1, 'b': 1}
d = {"a": 1}
d["b"] = d.get("b", 0) + 1
print(d)

# 3) Prediction: True False
print("a" in {"a": 1, "b": 2}, 1 in {"a": 1, "b": 2})

# 4) Prediction: 3
s = {3, 1, 3, 2}
s.add(1)
print(len(s))

# 5) Prediction: [2, 3]
print(sorted({1, 2, 3} & {2, 3, 4}))

# 6) Prediction: 80
student = {"name": "Ali", "marks": [72, 80]}
print(student["marks"][1])


# PART B — Task 3: Find and fix the bugs
print("\nTASK 05 — Task 3: Fixed program")
fruits = ["apple", "mango", "apple", "kiwi"]
count = {}
for fruit in fruits:
    count[fruit] = count.get(fruit, 0) + 1  # Fix 1: .get() supplies 0 for new fruits.
for fruit, number in count.items():        # Fix 2: Use .items(), not .item().
    print(fruit, number)
unique = set(fruits)
print(sorted(unique)[0])                   # Fix 3: A set cannot be indexed; sort it first.
print(sorted(unique))                      # Fix 4: Close the sorted() parentheses.


# PART B — Task 4: Phone book
print("\nTASK 05 — Task 4: Phone book")
phone_book = {}
while True:
    print("\n1) Add  2) Search  3) Delete  4) Show  5) Quit")
    choice = input("Choose: ").strip()
    if choice == "1":
        name = input("Name: ").strip()
        number = input("Number: ").strip()
        phone_book[name] = number
        print(f"Contact {name} saved.")
    elif choice == "2":
        name = input("Name to search: ").strip()
        number = phone_book.get(name)
        if number is not None:
            print(f"{name}: {number}")
        else:
            print("Not found")
    elif choice == "3":
        name = input("Name to delete: ").strip()
        if name in phone_book:
            del phone_book[name]
            print(f"{name} deleted.")
        else:
            print("Contact not found.")
    elif choice == "4":
        if phone_book:
            for name, number in phone_book.items():
                print(f"{name}: {number}")
        else:
            print("Phone book is empty.")
    elif choice == "5":
        print("Phone book closed.")
        break
    else:
        print("Invalid choice. Please choose 1 to 5.")


# PART B — Task 5: Your field — Option A: DNA base counter
print("\nTASK 05 — Task 5: DNA base counter")
dna_sequence = input("Enter a DNA sequence (A, T, G, C): ").strip().upper()
base_counts = {"A": 0, "T": 0, "G": 0, "C": 0}
invalid_bases = set()
for base in dna_sequence:
    if base in base_counts:
        base_counts[base] += 1
    else:
        invalid_bases.add(base)
print("DNA base counts:", base_counts)
if invalid_bases:
    print("Ignored non-ATGC characters:", sorted(invalid_bases))


# ############################################################
# TASK 06: FUNCTIONS & LIBRARIES (SESSION 06)
# ############################################################

print("\n" + "=" * 60)
print("TASK 06: FUNCTIONS & LIBRARIES")
print("=" * 60)

# PART A — Exercise 1: Predict the output
print("\nTASK 06 — Exercise 1")

# 1) Prediction: 8
def f(x):
    return x * 2
print(f(4))

# 2) Prediction: Hi, then None
def g():
    print("Hi")
r = g()
print(r)

# 3) Prediction: 15
def h(a, b=10):
    return a + b
print(h(5))

# 4) Prediction: 7.5
print(round(7.456, 1))

# 5) Prediction: 7.0
import math
print(math.sqrt(49))

# 6) Prediction: 0 a, then 1 b
for index, character in enumerate("ab"):
    print(index, character)


# PART A — Exercise 2: Find and fix 4 bugs
print("\nTASK 06 — Exercise 2: Fixed program")
def average(nums):  # Fix 1: Add colon and accept one list argument.
    total = sum(nums)
    avg = total / len(nums)
    return avg       # Fix 2: Return avg; otherwise the function returns None.
result = average([72, 95])  # Fix 3: Pass the two marks inside one list.
print(f"Average: {result}")
print(math.sqrt(16))       # Fix 4: Import/use math, not the nonexistent maths module.


# PART A — Exercise 3: BMI calculator
print("\nTASK 06 — Exercise 3: BMI calculator")
def calc_bmi(weight, height):
    """Return BMI using weight in kilograms and height in metres."""
    return weight / (height ** 2)

def bmi_category(bmi):
    """Return the BMI category for the supplied BMI value."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

weight = float(input("Weight (kg): "))
height = float(input("Height (m): "))
if height > 0:
    bmi = calc_bmi(weight, height)
    category = bmi_category(bmi)
    print(f"BMI: {bmi:.2f} ({category})")
else:
    print("Height must be greater than zero.")


# PART B — Task 1: Three functions
print("\nTASK 06 — Task 1: Three functions")
def circle_area(r):
    """Return the area of a circle with radius r."""
    return math.pi * (r ** 2)

def is_even(n):
    """Return True if n is even, otherwise return False."""
    return n % 2 == 0

def c_to_f(c):
    """Convert a temperature in Celsius to Fahrenheit."""
    return c * 9 / 5 + 32

print(f"circle_area(3): {circle_area(3):.2f}")
print("is_even(7):", is_even(7))
print("c_to_f(37):", c_to_f(37))


# PART B — Task 2: Predict the output
print("\nTASK 06 — Task 2: Predict the output")

# 1) Prediction: Salam, Sara!
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"
print(greet("Sara", "Salam"))

# 2) Prediction: 5, then None
def add(a, b):
    print(a + b)
x = add(2, 3)
print(x)

# 3) Prediction: (1, 9)
def min_max(nums):
    return min(nums), max(nums)
print(min_max([4, 9, 1]))

# 4) Prediction: (3, 2)
print(divmod(17, 5))

# 5) Prediction: ['fig', 'kiwi', 'mango']
print(sorted(["kiwi", "fig", "mango"], key=len))

# 6) Prediction: 5
from math import ceil
print(ceil(4.1))


# PART B — Task 3: Find and fix the bugs
print("\nTASK 06 — Task 3: Fixed program")
def get_total(nums):
    total = 0
    for n in nums:
        total += n
    return total  # Fix 1: Return must be inside the function.

result = get_total([10, 20, 30])
print(result)     # Fix 2: Print result, not an undefined variable total.
with open("total.txt", "w", encoding="utf-8") as file:  # Fix 3: Use write mode.
    file.write(str(result))  # Fix 4: write() needs a string, so convert the number.
print("Total saved to total.txt")


# PART B — Task 4: Grade report from a CSV file
print("\nTASK 06 — Task 4: Grade report from CSV")
import csv
from pathlib import Path

csv_path = Path("marks.csv")
# Create the assignment's sample CSV if it is not already in this folder.
if not csv_path.exists():
    sample_csv = "name,marks\nAli,72\nSara,95\nOmar,64\nHina,88\n"
    csv_path.write_text(sample_csv, encoding="utf-8")
    print("Sample marks.csv created.")

def get_grade(marks):
    """Return a letter grade based on the student's marks."""
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"

report_lines = []
all_marks = []
with csv_path.open("r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        name = row["name"]
        mark = int(row["marks"])
        grade = get_grade(mark)
        line = f"{name}: {mark} - {grade}"
        print(line)
        report_lines.append(line)
        all_marks.append(mark)

if all_marks:
    class_average = sum(all_marks) / len(all_marks)
    average_line = f"Class average: {class_average:.2f}"
    print(average_line)
    report_lines.append(average_line)

with open("report.txt", "w", encoding="utf-8") as report_file:
    report_file.write("\n".join(report_lines) + "\n")
print("Report saved to report.txt")

# Bonus: use pandas if it is installed.
try:
    import pandas as pd
    dataframe = pd.read_csv(csv_path)
    print("Pandas class average:", dataframe["marks"].mean())
except ImportError:
    print("Pandas bonus skipped. Install it with: pip install pandas")


# PART B — Task 5: Your field — Option A: GC content function
print("\nTASK 06 — Task 5: GC content function")
def gc_content(seq):
    """Return the percentage of G and C bases in a DNA sequence."""
    sequence = seq.upper()
    if len(sequence) == 0:
        return 0.0
    gc_count = 0
    for base in sequence:
        if base == "G" or base == "C":
            gc_count += 1
    return (gc_count / len(sequence)) * 100

print(f'GC content of "ATGCGC": {gc_content("ATGCGC"):.2f}%')
print(f'GC content of "ATATGC": {gc_content("ATATGC"):.2f}%')


# ============================================================
# END OF COMBINED TASK 05 + TASK 06
# ============================================================
