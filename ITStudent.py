class ITStudent:
    def __init__(self, name, student_id, programme, courses):
        self.name = name
        self.student_id = student_id
        self.programme = programme
        self.courses = courses

    def calculate_average(self):
        return sum(self.courses.values()) / len(self.courses)

    def get_status(self):
        return "Pass" if self.calculate_average() >= 50 else "Fail"

    def __str__(self):
        return (f"Name: {self.name}\n"
                f"Student ID: {self.student_id}\n"
                f"Programme: {self.programme}\n"
                f"Courses: {self.courses}\n"
                f"Average: {self.calculate_average():.2f}\n"
                f"Status: {self.get_status()}\n")
