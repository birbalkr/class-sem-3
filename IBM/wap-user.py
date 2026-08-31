# Write a Python program that takes a user's name, age, and marks in 3 subjects and prints their total marks, percentage, and grade.


def calculate_results(name, age, marks):
    total_marks = sum(marks)
    percentage = (total_marks / 300) * 100
    grade = ""

    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    else:
        grade = "F"

    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Total Marks: {total_marks}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")


input_name = input("Enter your name: ")
input_age = int(input("Enter your age: "))
input_marks = []
for i in range(3):
    mark = float(input(f"Enter marks for subject {i + 1}: "))
    input_marks.append(mark)

calculate_results(input_name, input_age, input_marks)