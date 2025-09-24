# # Python Logical and Comparison Operators - Coding Activities
# # Follow along with your instructor for Activities 1 and 2
# # Then complete the Self-Guided Component on your own
#
# print("=" * 60)
# print("ACTIVITY 1: COMPARISON OPERATORS")
# print("=" * 60)
# print("Follow along with your instructor - type the code as demonstrated")
# print("You'll be prompted to enter values - try different inputs!")
# print()
#
# # ACTIVITY 1: COMPARISON OPERATORS (10 minutes - Code along with instructor)
#
# print("1. EQUAL TO (==) and NOT EQUAL TO (!=)")
# print("-" * 40)
#
# # Example 1: Checking if numbers are equal
# age = int(input("Enter your age: "))
# if age == 16:
#     print("You are exactly 16 years old!")
# else:
#     print("You are not 16 years old.")
#
# # Example 2: Checking if strings are equal
# favorite_color = input("What's your favorite color? ")
# if favorite_color == "blue":
#     print("Blue is a great choice!")
# else:
#     print("That's a nice color too!")
#
# # Example 3: Not equal to
# grade = int(input("Enter your test grade: "))
# if grade != 100:
#     print("There's room for improvement!")
# else:
#     print("Perfect score!")
#
# print()
# print("2. GREATER THAN (>) and LESS THAN (<)")
# print("-" * 40)
#
# # Example 4: Greater than
# temperature = int(input("What's the temperature outside? "))
# if temperature > 70:
#     print("It's warm outside!")
# else:
#     print("It's cool outside.")
#
# # Example 5: Less than
# speed = int(input("How fast are you driving (mph)? "))
# speed_limit = 55
# if speed < speed_limit:
#     print("You're driving safely.")
# else:
#     print("Slow down!")
#
# print()
# print("3. GREATER THAN OR EQUAL (>=) and LESS THAN OR EQUAL (<=)")
# print("-" * 40)
#
# # Example 6: Greater than or equal to
# test_score = int(input("Enter your test score: "))
# if test_score >= 90:
#     print("Excellent work! A grade!")
# else:
#     print("Keep working hard!")
#
# # Example 7: Less than or equal to
# hours_worked = int(input("How many hours did you work today? "))
# if hours_worked <= 8:
#     print("Regular work day.")
# else:
#     print("Overtime!")
#
# print()
# print("4. EXPERIMENT WITH DIFFERENT VALUES")
# print("-" * 40)
# print("Run the program again and try different inputs!")
# print("Notice how the output changes based on your answers.")
# print()
#
# # Pause here for pair checking and Q&A before moving to Activity 2
#
# print("=" * 60)
# print("ACTIVITY 2: LOGICAL OPERATORS")
# print("=" * 60)
# print("Follow along with your instructor - type the code as demonstrated")
# print("You'll be prompted to enter values - try different combinations!")
# print()
#
# # ACTIVITY 2: LOGICAL OPERATORS (10 minutes - Code along with instructor)
#
# print("1. AND OPERATOR")
# print("-" * 40)
#
# # Example 1: Both conditions must be True
# age = int(input("Enter your age: "))
# license_response = input("Do you have a driver's license? (yes/no): ")
# has_license = license_response == "yes"
#
# if age >= 16 and has_license:
#     print("You can drive!")
# else:
#     print("You cannot drive yet.")
#
# # Example 2: Multiple number conditions
# grade = int(input("Enter your current grade: "))
# attendance = int(input("Enter your attendance percentage: "))
#
# if grade >= 80 and attendance >= 90:
#     print("You're doing great in class!")
# else:
#     print("Let's work on improvement.")
#
# print()
# print("2. OR OPERATOR")
# print("-" * 40)
#
# # Example 3: At least one condition must be True
# day = input("What day is it? ")
#
# if day == "Saturday" or day == "Sunday":
#     print("It's the weekend!")
# else:
#     print("It's a weekday.")
#
# # Example 4: Multiple ways to pass
# final_exam = int(input("Enter your final exam score: "))
# project_grade = int(input("Enter your project grade: "))
#
# if final_exam >= 80 or project_grade >= 90:
#     print("You passed the class!")
# else:
#     print("You need to retake the class.")
#
# print()
# print("3. NOT OPERATOR")
# print("-" * 40)
#
# # Example 5: Opposite of a condition
# rain_response = input("Is it raining outside? (yes/no): ")
# is_raining = rain_response == "yes"
#
# if not is_raining:
#     print("Great day for outdoor activities!")
# else:
#     print("Better stay inside.")
#
# # Example 6: Not equal (another way to write !=)
# user_input = input("Do you want to continue? (yes/no): ")
#
# if not user_input == "no":
#     print("You agreed to continue!")
# else:
#     print("You chose to stop.")
#
# print()
# print("4. COMBINING MULTIPLE OPERATORS")
# print("-" * 40)
#
# # Example 7: Complex conditions
# age = int(input("Enter your age: "))
# job_response = input("Do you have a job? (yes/no): ")
# has_job = job_response == "yes"
# gpa = float(input("Enter your GPA: "))
#
# if (age >= 16 and has_job) or gpa >= 3.0:
#     print("You're eligible for the scholarship!")
# else:
#     print("Keep working toward your goals.")
#
# print()
# print("EXPERIMENT WITH DIFFERENT COMBINATIONS!")
# print("Run the program again and try different answers.")
# print("Notice how AND requires ALL conditions to be True")
# print("Notice how OR requires AT LEAST ONE condition to be True")
# print("Notice how NOT flips True to False and False to True")
# print()
#
# # Pause here for second pair checking and Q&A session
#
# print("=" * 80)
# print("SELF-GUIDED COMPONENT: INDEPENDENT PRACTICE")
# print("=" * 80)
# print("Complete the following challenges on your own.")
# print("Follow the TODO comments for step-by-step guidance.")
# print("Test your code to make sure it works correctly!")
# print("Submit your completed file when finished.")
# print()
#
# # SELF-GUIDED COMPONENT (20 minutes - Independent work)
#
# print("CHALLENGE 1: GRADE CALCULATOR")
# print("-" * 40)
# print("Create a program that determines letter grades based on a numerical score.")
# print("Grading Scale:")
# print("  A: 90 or above")
# print("  B: 80-89")
# print("  C: 70-79")
# print("  F: below 70")
# print()
#
# # TODO: Create a variable called 'grade' and assign it a number (try 85 first)
# # TODO: Write an if statement to check if grade >= 90, print "You got an A!"
# # TODO: Add an else statement
# # TODO: Inside the else, write another if to check if grade >= 80, print "You got a B!"
# # TODO: Add another else statement
# # TODO: Inside that else, write another if to check if grade >= 70, print "You got a C!"
# # TODO: Add a final else statement that prints "You got an F."
# # TODO: Test your code with different grade values: 95, 83, 76, 65
#
# print()
# print("CHALLENGE 2: WEATHER ADVISOR")
# print("-" * 40)
# print("Create a program that gives clothing advice based on weather conditions.")
# print("Rules:")
# print("  If temperature > 75 AND not raining: 'Wear shorts and a t-shirt!'")
# print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
# print("  Otherwise: 'Dress comfortably!'")
# print()
#
# # TODO: Create a variable called 'temperature' and assign it a number (try 80 first)
# # TODO: Create a variable called 'is_raining' and assign it True or False
# # TODO: Create a variable called 'is_snowing' and assign it True or False
# # TODO: Write an if statement using 'and' and 'not': if temperature > 75 and not is_raining
# # TODO: Inside the if, print "Wear shorts and a t-shirt!"
# # TODO: Add an else statement
# # TODO: Inside the else, write another if using 'or': if temperature <= 32 or is_snowing
# # TODO: Inside that if, print "Wear a heavy coat and boots!"
# # TODO: Add a final else that prints "Dress comfortably!"
# # TODO: Test with different values:
# #       Try: temp=80, raining=False, snowing=False
# #       Try: temp=25, raining=False, snowing=True
# #       Try: temp=60, raining=True, snowing=False
#
# print("=" * 80)
# print("SUBMISSION CHECKLIST:")
# print("□ Challenge 1 (Grade Calculator) completed and tested with multiple values")
# print("□ Challenge 2 (Weather Advisor) completed and tested with multiple scenarios")
# print("□ All TODO comments have been replaced with working code")
# print("□ Code runs without errors")
# print("□ Output makes sense for the given inputs")
# print("=" * 80)
#
# print("Great work learning about comparison and logical operators!")
# print("Remember: == (equal), != (not equal), <, >, <=, >=")
# print("Remember: and (both true), or (at least one true), not (opposite)")




# SELF-GUIDED COMPONENT (20 minutes - Independent work)

print("CHALLENGE 1: GRADE CALCULATOR")
print("-" * 40)
print("Create a program that determines letter grades based on a numerical score.")
print("Grading Scale:")
print("  A: 90 or above")
print("  B: 80-89")
print("  C: 70-79")
print("  F: below 70")
print()

# TODO: Create a variable called 'grade' and assign it a number (try 85 first)
grade = 85
if grade >= 90:
    print("you gor am A")
else:
    if grade >= 80:
        print("you gor am B")
    else:
        if grade >= 70:
            print("you got am C")
        else:
            print("you got am F")

# TODO: Inside that else, write another if to check if grade >= 70, print "You got a C!"
# TODO: Add a final else statement that prints "You got an F."
# TODO: Test your code with different grade values: 95, 83, 76, 65





