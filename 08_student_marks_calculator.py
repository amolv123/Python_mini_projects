# Student Marks Calculator
name = input("Enter student name: ")
subjects = ["Python", "Database", "Computer Networks"]
marks = []

for subject in subjects:
    while True:
        try:
            mark = float(input(f"Enter {subject} marks (0-100): "))
            if 0 <= mark <= 100:
                marks.append(mark)
                break
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Enter a valid number.")

total = sum(marks)
average = total / len(marks)

if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 40:
    grade = "D"
else:
    grade = "F"

print("\\nStudent:", name)
print("Total:", total, "/", len(subjects) * 100)
print(f"Average: {average:.2f}%")
print("Grade:", grade)
