# Function to calculate grade
def calculate_grade(marks):

    if marks >= 90:
        grade = "A"
        message = "Excellent Work! Keep shining!"

    elif marks >= 80:
        grade = "B"
        message = "Very Good! Keep it up!"

    elif marks >= 70:
        grade = "C"
        message = "Good effort! You can do even better"

    elif marks >= 60:
        grade = "D"
        message = "Keep practicing and improve"

    else:
        grade = "F"
        message = "Don't give up. Try again"

    return grade, message


# Input student name
student_name = input("Enter student name: ")

# Validation using while loop
while True:

    marks = int(input("Enter marks (0-100): "))

    if marks >= 0 and marks <= 100:
        break

    else:
        print("Invalid input! Marks must be between 0 and 100")


# Function call
grade, message = calculate_grade(marks)

# Display result

print("\nRESULT FOR", student_name.upper())
print("Marks:", marks, "/100")
print("Grade:", grade)
print("Message:", message)