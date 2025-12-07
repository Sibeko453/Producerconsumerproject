import socket
import xml.etree.ElementTree as ET
from ITStudent import ITStudent

def process_student_xml(xml_data):
    root = ET.fromstring(xml_data)

    name = root.find("Name").text
    student_id = root.find("StudentID").text
    programme = root.find("Programme").text

    courses = {}
    for course in root.find("Courses"):
        courses[course.attrib['name']] = int(course.text)

    student = ITStudent(name, student_id, programme, courses)

    print("\n[CONSUMER] Received Student Info:")
    print(student)

def run_client():
    host = 'localhost'
    port = 8888

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((host, port))
    print("[CLIENT] Connected to producer")

    buffer = ""

    while True:
        data = s.recv(4096)
        if not data:
            break

        buffer += data.decode()

        while "<END>" in buffer:
            xml_data, buffer = buffer.split("<END>", 1)
            process_student_xml(xml_data)

    s.close()
    print("[CLIENT] Connection closed.")

if __name__ == "__main__":
    run_client()

