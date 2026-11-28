
print("===== STUDENT MARKS CALCULATOR =====")

name = input("Enter student name: ")

mark1 = int(input("Enter Subject 1 marks: "))
mark2 = int(input("Enter Subject 2 marks: "))
mark3 = int(input("Enter Subject 3 marks: "))
mark4 = int(input("Enter Subject 4 marks: "))
mark5 = int(input("Enter Subject 5 marks: "))

total = mark1 + mark2 + mark3 + mark4 + mark5

average = total / 5

percentage = (total / 500) * 100

print("\n===== STUDENT RESULT =====")

print("Student Name:", name)
print("Total Marks:", total)
print("Average Marks:", average)
print("Percentage:", percentage, "%")

if percentage >= 90:
    print("Grade: A")
elif percentage >= 75:
    print("Grade: B")
elif percentage >= 60:
    print("Grade: C")
elif percentage >= 40:
    print("Grade: D")
else:
    print("Grade: Fail")

