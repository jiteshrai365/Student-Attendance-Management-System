from user import User

class Faculty(User):
    def display_info(self):
        print("Faculty Name:", self.name)
