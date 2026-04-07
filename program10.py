name = input("Enter Student Name: ")
dob = input("Enter Date of Birth (DD/MM/YYYY): ")
reg_no = input("Enter Registration Number: ")

default_time = "10:00 AM"
marks = []
for i in range(1, 6):
    m = float(input(f"Enter marks for subject {i}: "))
    marks.append(m)
total = sum(marks)
percentage = total / 5
if percentage >= 90: 
    message = "Excellent"
elif percentage >= 75:
    message = "Very Good"
elif percentage >= 50:
    message = "Pass"
else:
    message = "Fail"
print("\n----- Student Details -----")
print("Name:", name)
print("DOB:", dob)
print("Registration Number:", reg_no)
print("Exam Time:", default_time)

print("\nMarks:", marks)
print("Total Marks:", total)
print("Percentage:", percentage, "%")
print("Result:", message)