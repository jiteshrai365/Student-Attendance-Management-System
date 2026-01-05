import csv

class Attendance:
    def mark_attendance(self, roll_no, status):
        with open("data/attendance.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([roll_no, status])
