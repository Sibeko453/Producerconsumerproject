import os
import random
import xml.etree.ElementTree as ET
from ITStudent import ITStudent

class Producer:
    def __init__(self, buffer, data_dir):
        self.buffer = buffer
        self.data_dir = data_dir
        self.names = ["Lindelwa", "Sibongile", "Thabo", "Nomsa", "Sipho"]
        self.programmes = ["BSc IT", "BSc CS", "BSc SE"]
        self.courses_list = ["CSC411", "CSC412", "CSC413"]

    def generate_random_student(self):
        name = random.choice(self.names)
        student_id = str(random.randint(10000000, 99999999))
        programme = random.choice(self.programmes)
        courses = {course: random.randint(30, 90) for course in self.courses_list}
        return ITStudent(name, student_id, programme, courses)

    def wrap_to_xml(self, student, file_path):
        root = ET.Element("ITStudent")
        ET.SubElement(root, "Name").text = student.name
        ET.SubElement(root, "StudentID").text = student.student_id
        ET.SubElement(root, "Programme").text = student.programme

        courses_elem = ET.SubElement(root, "Courses")
        for course, mark in student.courses.items():
            c = ET.SubElement(courses_elem, "Course", name=course)
            c.text = str(mark)

        tree = ET.ElementTree(root)
        tree.write(file_path)

    def run(self):
        for i in range(1, 11):  # Produce 10 students
            student = self.generate_random_student()
            file_name = f"student{i}.xml"
            file_path = os.path.join(self.data_dir, file_name)
            self.wrap_to_xml(student, file_path)
            print(f"[PRODUCER] Created {file_name}")
            self.buffer.insert(i)
