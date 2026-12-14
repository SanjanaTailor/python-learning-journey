
# ==========================================
# Python Learning Journey - Day 02
# Topic: Conditional Statements, Loops
#        and Functions
# ==========================================


# 1. Conditional Statements
print("\n--- 1. Conditional Statements ---")

marks = 82

if marks >= 90:
    print("Grade: Excellent")
elif marks >= 75:
    print("Grade: Very Good")
elif marks >= 60:
    print("Grade: Good")
elif marks >= 40:
    print("Grade: Pass")
else:
    print("Grade: Fail")


# 2. For Loop - Multiplication Table
print("\n--- 2. Multiplication Table ---")

number = 5

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")


# 3. While Loop
print("\n--- 3. While Loop ---")

counter = 1

while counter <= 5:
    print("Counter:", counter)
    counter += 1


# 4. Sum of Numbers from 1 to 100
print("\n--- 4. Sum of Numbers ---")

total = 0

for number in range(1, 101):
    total += number



print("Sum from 1 to 100:", total)


# 5. Find Even Numbers in a List
print("\n--- 5. Even Numbers ---")

numbers = [10, 15, 20, 25, 30, 35, 40]

for number in numbers:
    if number % 2 == 0:
        print(number)


# 6. Functions - Basic Calculator
print("\n--- 6. Functions ---")

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


print("Addition:", add(10, 5))
print("Subtraction:", subtract(10, 5))
print("Multiplication:", multiply(10, 5))
print("Division:", divide(10, 5))


# 7. Function - Check Even or Odd
print("\n--- 7. Even or Odd Function ---")

def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    return "Odd"


print("12 is:", check_even_odd(12))
print("7 is:", check_even_odd(7))


# 8. Function - Find Largest Number
print("\n--- 8. Find Largest Number ---")

def find_largest(a, b, c):
    return max(a, b, c)


print("Largest number:", find_largest(10, 25, 15))


print("\nDay 02 practice completed!")
