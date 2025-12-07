import socket
import xml.etree.ElementTree as ET
import random
from ITStudent import ITStudent

def create_student_xml():
    names = ["Lindelwa", "Sibongile", "Thabo", "Nomsa", "Sipho"]
    programmes = ["BSc IT", "BSc CS", "BSc SE"]
    courses = ["CSC411", "CSC412", "CSC413"]

    name = random.choice(names)
    student_id = str(random.randint(10000000, 99999999))
    programme = random.choice(programmes)
    marks = {course: random.randint(30, 90) for course in courses}

    student = ITStudent(name, student_id, programme, marks)

    # Create XML
    root = ET.Element("ITStudent")
    ET.SubElement(root, "Name").text = student.name
    ET.SubElement(root, "StudentID").text = student.student_id
    ET.SubElement(root, "Programme").text = student.programme

    courses_elem = ET.SubElement(root, "Courses")
    for course, mark in marks.items():
        c = ET.SubElement(courses_elem, "Course", name=course)
        c.text = str(mark)

    xml_data = ET.tostring(root, encoding='unicode')
    return xml_data

def run_server():
    host = 'localhost'
    port = 8888

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((host, port))
    s.listen(1)

    print(f"[SERVER] Waiting for consumer to connect on {host}:{port}...")
    conn, addr = s.accept()
    print(f"[SERVER] Connected to {addr}")

    # Send 5 student XMLs
    for i in range(5):
        xml_data = create_student_xml()
        conn.send((xml_data + "<END>").encode())
        print(f"[SERVER] Sent student {i+1}")
    conn.close()
    s.close()
    print("[SERVER] Connection closed.")

if __name__ == "__main__":
    run_server()
