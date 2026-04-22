print("Enter total number of working days:")
working_days = int(input())

print("Enter total number of days for absence:")
absence_days = int(input())

attended_days = working_days - absence_days
percentage = (attended_days / working_days) * 100

print(f"Attendance percentage: {percentage:.2f}%")

if percentage >= 75:
    print("The student can attend the exam.")
else:
    print("The student cannot sit in the exam.")