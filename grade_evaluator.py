# grade_evaluator.py

# Ask the user for their name and score
name = input("Enter your name: ")
score = int(input("Enter your score (0-100): "))

# Determine grade using if-elif-else
if 90 <= score <= 100:
    grade = "A"
elif 80 <= score <= 89:
    grade = "B"
elif 70 <= score <= 79:
    grade = "C"
elif 60 <= score <= 69:
    grade = "D"
elif 0 <= score < 60:
    grade = "F"
else:
    grade = "Invalid score (must be between 0 and 100)."

# Print formatted result
print(f"\nStudent: {name}")
print(f"Score: {score}")
print(f"Grade: {grade}")
