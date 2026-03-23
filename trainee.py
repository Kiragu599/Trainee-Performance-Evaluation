# Step 1: Capture trainee's full name
name = input("Enter trainee full name: ")

# Step 2: Capture scores
python_syntax = float(input("Enter Python Syntax score: "))
problem_solving = float(input("Enter Problem Solving score: "))
mini_project = float(input("Enter Mini Project score: "))

# Step 3: Calculate total score
total = python_syntax + problem_solving + mini_project

# Step 4: Calculate average score
average = total / 3

# Step 5: Assign performance grade
if average >= 80:
    grade = "Excellent"
elif average >= 70:
    grade = "Very Good"
elif average >= 60:
    grade = "Good"
elif average >= 50:
    grade = "Fair"
else:
    grade = "Needs Improvement"

# Step 6: Determine completion status
if average >= 50:
    status = "Competent"
else:
    status = "Not Yet Competent"

# Step 7: Display training report
print("\n--- Training Performance Report ---")
print("Trainee Name:", name)
print("Python Syntax Score:", python_syntax)
print("Problem Solving Score:", problem_solving)
print("Mini Project Score:", mini_project)
print("Total Score:", total)
print("Average Score:", average)
print("Performance Grade:", grade)
print("Completion Status:", status)