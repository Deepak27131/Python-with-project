# Data Structures Practice
# Covers list comprehension, filtering, dictionary operations, and recursion.

# 1. Sum of Squares using List Comprehension
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squares = [x**2 for x in numbers]
sum_squares = sum(squares)
print(f"Numbers: {numbers}")
print(f"Squares: {squares}")
print(f"Sum of squares: {sum_squares}")

# 2. Filter Even Numbers
even_numbers = [x for x in numbers if x % 2 == 0]
print(f"Even numbers: {even_numbers}")

# 3. Dictionary Operations
student_scores = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78,
    "Diana": 95
}

# Finding the student with the highest score
highest_score = 0
top_student = ""

for student, score in student_scores.items():
    if score > highest_score:
        highest_score = score
        top_student = student

print(f"Top student: {top_student} with score {highest_score}")

# 4. Factorial using Recursion
def factorial_recursive(n):
    if n < 0:
        return "Factorial is not defined for negative numbers"
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial_recursive(n - 1)

number = 5
print(f"Factorial of {number} is {factorial_recursive(number)}")

# Sample Output:
# Numbers: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Squares: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# Sum of squares: 385
# Even numbers: [2, 4, 6, 8, 10]
# Top student: Diana with score 95
# Factorial of 5 is 120
