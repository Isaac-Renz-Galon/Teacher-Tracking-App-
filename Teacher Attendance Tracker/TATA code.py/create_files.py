import csv
import os

def create_files():

    if not os.path.exists("teachers.csv"):

        with open("teachers.csv", "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(["Username", "Password"])
            writer.writerow(["admin", "admin123"])

    if not os.path.exists("Subjects.csv"):

        with open("Subjects.csv", "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(["Subject Name", "Subject Code"])

    if not os.path.exists("Blocks.csv"):

        with open("Blocks.csv", "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(["Course", "Block Name"])

    if not os.path.exists("Students.csv"):

        with open("Students.csv", "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(["Student Name", "Student ID"])

    if not os.path.exists("attendance.csv"):

        with open("attendance.csv", "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(["Student ID", "Student Name", "Attendance Status"])