from student import Student
from faculty import Faculty
from attendance import Attendance

# Create objects
student1 = Student("Rai Jitesh", "101")
faculty1 = Faculty("Mr. Kumar")

# Display details
student1.display_info()
faculty1.display_info()

# Mark attendance
attendance = Attendance()
attendance.mark_attendance("101", "Present")

print("Attendance marked successfully")

