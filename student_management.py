import json
import os

class StudentManagementSystem:
    """
    Demonstrates File I/O and Dictionary manipulation.
    """
    FILE_NAME = "students.json"

    def __init__(self):
        self.students = self.load_data()

    def load_data(self):
        if os.path.exists(self.FILE_NAME):
            with open(self.FILE_NAME, "r") as f:
                return json.load(f)
        return {}

    def save_data(self):
        with open(self.FILE_NAME, "w") as f:
            json.dump(self.students, f, indent=4)

    def add_student(self, roll_no, name, grade):
        if roll_no in self.students:
            print("Student already exists!")
        else:
            self.students[roll_no] = {"name": name, "grade": grade}
            self.save_data()
            print(f"Added student: {name}")

    def view_students(self):
        if not self.students:
            print("No students found.")
            return
        for roll, info in self.students.items():
            print(f"Roll No: {roll} | Name: {info['name']} | Grade: {info['grade']}")

if __name__ == "__main__":
    system = StudentManagementSystem()
    system.add_student("101", "Alice Smith", "A")
    system.add_student("102", "Bob Jones", "B+")
    print("\nCurrent Student Database:")
    system.view_students()
