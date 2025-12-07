import os
import time
import xml.etree.ElementTree as ET
from ITStudent import ITStudent

class Consumer:
    def __init__(self, buffer, data_dir):
        self.buffer = buffer
        self.data_dir = data_dir

    def unwrap_from_xml(self, file_path):
        tree = ET.parse(file_path)
        root = tree.getroot()

        name = root.find("Name").text
        student_id = root.find("StudentID").text
        programme = root.find("Programme").text

        courses = {}
        for course in root.find("Courses"):
            courses[course.attrib['name']] = int(course.text)

        return ITStudent(name, student_id, programme, courses)

    def run(self):
        while True:
            item = self.buffer.remove()
            file_name = f"student{item}.xml"
            file_path = os.path.join(self.data_dir, file_name)

            if not os.path.exists(file_path):
                print(f"[CONSUMER] File {file_name} not found.")
                continue

            student = self.unwrap_from_xml(file_path)
            print(f"\n[CONSUMER] Processing {file_name}")
            print(student)

            os.remove(file_path)
            print(f"[CONSUMER] Deleted {file_name}")
            time.sleep(1)  # simulate processing delay
