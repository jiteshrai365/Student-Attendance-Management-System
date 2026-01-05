from user import User

class Student(User):
    def __init__(self, name, roll_no):
        super().__init__(name)
        self.roll_no = roll_no

    def display_info(self):
        print("Student Name:", self.name)
        print("Roll No:", self.roll_no)
