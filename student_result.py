# Student Result Evaluation using Conditionals and Boolean Logic

# Input
student_name = input("Enter student name: ")
maths = int(input("Enter Maths marks: "))
science = int(input("Enter Science marks: "))
english = int(input("Enter English marks: "))

# Validation
if maths < 0 or maths > 100 or science < 0 or science > 100 or english < 0 or english > 100:
    print("Invalid marks entered")
else:
    # Calculations
    total_marks = maths + science + english
    percentage = total_marks / 3

    # Display basic details
    print("\nStudent Name:", student_name)
    print("Total Marks:", total_marks)
    print("Percentage:", format(percentage, ".2f"))

    # Pass / Fail
    if maths < 40 or science < 40 or english < 40:
        print("Status: FAIL")
    else:
        print("Status: PASS")

        # Grade calculation
        if percentage >= 75:
            grade = "A"
        elif percentage >= 60:
            grade = "B"
        else:
            grade = "C"

        print("Grade:", grade)