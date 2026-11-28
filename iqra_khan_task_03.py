# ============================================================
# BioSkillz CodeStart — Python Foundations | Batch 01
# TASK 03: Loops (Session 03)
# ============================================================
#
# Name            : Iqra Raheem
# GitHub username : binteraheem614-png
# Date            : 28-11-2026
#
# ============================================================

# ############################################################
# PART A: SESSION EXERCISES
# ############################################################

# Exercise 1: Predict the output

# 1) Prediction:
# Hi 0
# Hi 1
# Hi 2
for i in range(3):
    print("Hi", i)

# 2) Prediction: 12
x = 0
for i in range(1, 4):
    x += i * 2
print(x)

# 3) Prediction: 321
for i in range(3, 0, -1):
    print(i, end="")
print()

# 4) Prediction: co
for ch in "code":
    if ch == "d":
        break
    print(ch, end="")
print()

# 5) Prediction: 1 2 4 5
for i in range(6):
    if i % 3 == 0:
        continue
    print(i, end=" ")
print()

# 6) Prediction: 2 5 8
for i in range(2, 10, 3):
    print(i, end=" ")
print()


# Exercise 2: Find and fix 4 bugs

count = 1
while count <= 5:             # Fix 1: Added the missing colon.
    print(count)
    count += 1                 # Fix 2: Increment count so the loop stops.

total = 0                      # Fix 3: Initialize total before the loop.
for i in range(1, 6):           # Fix 4: Use 6 so that 5 is included.
    total += i
print("Sum of 1 to 5:", total)


# Exercise 3: Number guessing game

import random
secret = random.randint(1, 10)

tries = 0
while True:
    guess = int(input("Guess (1-10): "))
    tries += 1

    if guess == secret:
        print(f"Correct! You took {tries} tries")
        break
    elif guess > secret:
        print("Too high")
    else:
        print("Too low")


# ############################################################
# PART B: TASKS
# ############################################################

# Task 1: Multiplication table

number = int(input("Enter a number for its multiplication table: "))

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")


# Task 2: Predict the output

# 1) Prediction: 1 4 9
for i in range(1, 4):
    print(i * i, end=" ")
print()

# 2) Prediction: 18
total = 0
for i in range(0, 10, 3):
    total += i
print(total)

# 3) Prediction:
# 3
# 2
# 1
n = 3
while n > 0:
    print(n)
    n -= 1

# 4) Prediction: lp
for ch in "loop":
    if ch == "o":
        continue
    print(ch, end="")
print()

# 5) Prediction: 10
count = 0
for i in range(5):
    for j in range(2):
        count += 1
print(count)

# 6) Prediction: 5 3 1
for i in range(5, 0, -2):
    print(i, end=" ")
print()


# Task 3: Find and fix the bugs

total = 0
for i in range(1, 11):          # Fix 1: Added colon and included 10.
    if i % 2 == 0:              # Fix 2: Use == to compare, not =.
        total += i
print("Sum of even numbers 1-10:", total)

count = 10
while count > 0:
    print(count)
    count -= 1                  # Fix 3: Decrease count to avoid an infinite loop.


# Task 4: Character counter

sentence = input("Enter a sentence: ")

vowels = 0
digits = 0
spaces = 0

for ch in sentence.lower():
    if ch in "aeiou":
        vowels += 1
    if ch.isdigit():
        digits += 1
    if ch == " ":
        spaces += 1

print("Vowels:", vowels)
print("Digits:", digits)
print("Spaces:", spaces)


# Task 5: Your field — Option A: GC content
# This calculates the percentage of G and C bases in a DNA sequence.

sequence = input("Enter a DNA sequence (A, T, G, C): ").strip().upper()

gc_count = 0
for base in sequence:
    if base == "G" or base == "C":
        gc_count += 1

if len(sequence) > 0:
    gc_content = (gc_count / len(sequence)) * 100
    print(f"GC content: {gc_content:.1f}%")
else:
    print("Please enter a DNA sequence.")
