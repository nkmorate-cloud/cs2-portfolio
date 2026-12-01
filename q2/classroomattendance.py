print("Classroom Attendance Counter")

attendance = ["Present", "Absent", "Present", "Present", "Absent", "Present"]

for i in range(len(attendance)):
    print(f"Student {i + 1}: {attendance[i]}")

present_count = attendance.count("Present")

absent_count = attendance.count("Absent")

total_students = len(attendance)

print("Attendance Summary")
print("Total Students:", total_students)
print("Present:", present_count)
print("Absent:", absent_count)
