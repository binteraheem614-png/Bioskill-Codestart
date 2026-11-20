"""
PYTHON TASK 02
String Explorer | Predict | Debugging | Conditions

Student: Write your name here
File name for submission: yourname_task_02.py
"""


# ============================================================
# EXERCISE 1 — WARM-UP
# ============================================================
print("\n===== EXERCISE 1: WARM-UP =====")

# Q1. Ask the user for their name and print a welcome message.
name = input("Enter your name: ")
print("Welcome,", name + "!")

# Q2. Ask the user for their age and print their age next year.
age = int(input("Enter your age: "))
print("Next year you will be", age + 1)

# Q3. Ask the user for a number and print its double.
num = float(input("Enter a number: "))
print("Double of", num, "is", num * 2)


# ============================================================
# EXERCISE 2 — PREDICT THE OUTPUT
# ============================================================
print("\n===== EXERCISE 2: PREDICT =====")

# Q1. What will this print?
number = 8
print(number + 2 * 3)

# Your prediction: 14
# Reason: multiplication happens first (2*3 = 6), then 8 + 6 = 14.


# Q2. What will this print?
word = "Python"
print(word[0])
print(word[-1])

# Your prediction: P (first line), n (second line)
# Reason: index 0 is the first letter, index -1 is the last letter.


# Q3. What will this print?
marks = 65
if marks >= 40:
    print("Pass")
else:
    print("Fail")

# Your prediction: Pass
# Reason: 65 is greater than or equal to 40.


# ============================================================
# EXERCISE 3 — FIX THE BUGS
# ============================================================
print("\n===== EXERCISE 3: DEBUGGING =====")

# Bug 1:
# Mistake: there is no comma (or +) between "Hello" and name.
name = input("Enter your name: ")
print("Hello", name)           # fixed: added a comma

# Bug 2:
# Mistake: input() returns a string, and you cannot add a string + an int.
age = input("Enter your age: ")
print(int(age) + 1)            # fixed: convert age to int first

# Bug 3:
# Mistake: "biology" has 7 letters, so valid indexes are 0 to 6.
# word[7] gives IndexError (index out of range).
word = "biology"
print(word[6])                 # fixed: last letter is at index 6 (or word[-1])

# Bug 4:
# Mistake: the if statement is missing a colon (:) at the end.
if 10 > 5:                     # fixed: added colon
    print("Ten is greater")


# ============================================================
# T1 — STRING EXPLORER
# ============================================================
print("\n===== T1: STRING EXPLORER =====")

word = input("Enter a word: ")
print("Length:", len(word))
print("First letter:", word[0])
print("Last letter:", word[-1])
print("Reversed:", word[::-1])
print("Uppercase:", word.upper())

vowels = "aeiou"
count = 0
for letter in word.lower():    # lower() makes it work for uppercase too
    if letter in vowels:
        count += 1
print("Number of vowels:", count)


# ============================================================
# T2 — PREDICT
# ============================================================
print("\n===== T2: PREDICT =====")

# Snippet 1:
x = 5
y = 2
print(x ** y)

# Your prediction: 25
# Reason: ** is the power operator, 5 squared = 25.


# Snippet 2:
text = "Molecular"
print(text[1:5])

# Your prediction: olec
# Reason: slice starts at index 1 ('o') and stops before index 5,
# so it takes indexes 1,2,3,4 = o, l, e, c.


# Snippet 3:
marks = 75
if marks >= 40:
    print("C")
elif marks >= 70:
    print("B")
else:
    print("F")

# Your prediction: C
# Reason: 75 >= 40 is True, so the first branch runs and the rest are skipped.
# (This is a logic bug: the >= 70 check should come first.)


# ============================================================
# T3 — FIX: FIND AND FIX 4 BUGS
# ============================================================
print("\n===== T3: FIX THE BUGS =====")

# Bugs found:
# 1. marks = input(...) gives a string -> must convert with int()/float()
# 2. missing colon after "if marks >= 40"
# 3. missing colon after "else"
# 4. student name was printed only for passing students; it should
#    be printed for both Pass and Fail.

student_name = input("Enter student name: ")
marks = int(input("Enter marks: "))
print("Student:", student_name)
if marks >= 40:
    print("Result: Pass")
else:
    print("Result: Fail")


# ============================================================
# T4 — LEAP YEAR CHECKER
# ============================================================
print("\n===== T4: LEAP YEAR CHECKER =====")

year = int(input("Enter a year: "))
if year % 400 == 0:
    print(year, "is a leap year.")
elif year % 100 == 0:
    print(year, "is NOT a leap year.")
elif year % 4 == 0:
    print(year, "is a leap year.")
else:
    print(year, "is NOT a leap year.")

# Test results: 2024 -> leap, 1900 -> not leap, 2000 -> leap, 2023 -> not leap


# ============================================================
# T5 — YOUR FIELD: BIOLOGY VALUE CLASSIFIER
# ============================================================
print("\n===== T5: BIOLOGY VALUE CLASSIFIER =====")

ph = float(input("Enter a pH value: "))
if ph < 0 or ph > 14:
    print(f"A pH of {ph} is outside the usual pH scale (0-14).")
elif ph < 7:
    print(f"A pH of {ph} is Acidic.")
elif ph == 7:
    print(f"A pH of {ph} is Neutral.")
else:
    print(f"A pH of {ph} is Basic / Alkaline.")


# ============================================================
# FINAL CHECKLIST
# ============================================================
# [x] Exercises 1-3 completed
# [x] T1 String Explorer completed
# [x] T2 predictions written and checked
# [x] T3 all 4 bugs fixed
# [x] T4 tested with 2024, 1900, 2000, 2023
# [x] T5 biology classifier completed
# [ ] File renamed to yourname_task_02.py
# [ ] Code saved and uploaded to GitHub
