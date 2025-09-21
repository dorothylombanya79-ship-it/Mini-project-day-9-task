# grade_evaluator.py

# Ask user for name and score
name = input("Enter your name: ")
score = int(input("Enter your score (0–100): "))

# Determine grade using if-elif-else
if 90 <= score <= 100:
    grade = "A"
elif 80 <= score <= 89:
    grade = "B"
elif 70 <= score <= 79:
    grade = "C"
elif 60 <= score <= 69:
    grade = "D"
else:
    grade = "F"

# Print the result
print("\n--- Grade Report ---")
print(f"Student: {name}")
print(f"Score: {score}")
print(f"Grade: {grade}")
