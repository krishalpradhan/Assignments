# Grade Classifier
def grade_classifier():
  
# Ask User to input score in list format
    student_score = input("Please enter student's score (Example: 92, 96, 98, 70, 89): ")

# Change Input Score in List format seperated by Commas
    student_score = student_score.split(",")

# Loop through each score
    for score in student_score:
        score = float(score)

 # Check the grade
        if score >= 90:
            grade = "A"
        elif score >= 80:
            grade = "B"
        elif score >= 70:
            grade = "C"
        elif score >= 60:
            grade = "D"
        else:
            grade = "F"

# Print score and grade
        print(f"Score: {score: .1f}", "Grade:", grade)

# Call the function
grade_classifier()
