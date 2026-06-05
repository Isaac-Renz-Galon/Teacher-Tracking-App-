import csv

# SUBJECT

class Subject:

    def __init__(self, subject_name, subject_code):

        self.subjectName = subject_name
        self.subjectCode = subject_code

    def addSubject(self):

        with open("subjects.csv", "a", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([self.subjectName, self.subjectCode])

        print("\nSubject Added Successfully!")

# BLOCK

class Block:

    def __init__(self, Course, Block_Name):

        self.Course = Course
        self.Block_Name = Block_Name

    def addBlock(self):

        with open("blocks.csv", "a", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([self.Course, self.Block_Name])

        print("\nBlock Added Successfully!")

# STUDENT

class Student:

    def __init__(self, student_name, student_id):

        self.studentName = student_name
        self.studentID = student_id

    def addStudent(self):

        with open("students.csv", "a", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([self.studentName, self.studentID])

        print("\nStudent Added Successfully!")

# MENU

def add():

    while True:

        print("\n========== Add Data ==========")
        print("1. Add Subject")
        print("2. Add Block")
        print("3. Add Student")
        print("4. Back")

        choice = input("Enter Choice: ")

        # ADD SUBJECT
        if choice == "1":

            subject_name = input("Enter Subject Name: ")
            subject_code = input("Enter Subject Code: ")

            subject = Subject(subject_name, subject_code)

            subject.addSubject()

        # ADD BLOCK
        elif choice == "2":

            Course = input("Enter Course: ")
            Block_Name = input("Enter Block Name: ")

            block = Block(Course, Block_Name)

            block.addBlock()

        # ADD STUDENT
        elif choice == "3":

            student_name = input("Enter Student Name: ")
            student_id = input("Enter Student ID: ")

            student = Student(student_name, student_id)

            student.addStudent()

        # BACK
        elif choice == "4":

            break

        else:

            print("Invalid Choice!")