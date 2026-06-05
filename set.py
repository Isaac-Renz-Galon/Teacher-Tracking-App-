import csv

def status():

    students = []
    subjects = []
    blocks = []

    # =========================================
    # LOAD STUDENTS
    # =========================================

    with open("Students.csv", "r") as file:

        reader = csv.reader(file)

        next(reader)

        for row in reader:

            students.append(row)

    # =========================================
    # LOAD SUBJECTS
    # =========================================

    with open("Subjects.csv", "r") as file:

        reader = csv.reader(file)

        next(reader)

        for row in reader:

            subjects.append(row)

    # =========================================
    # LOAD BLOCKS
    # =========================================

    with open("Blocks.csv", "r") as file:

        reader = csv.reader(file)

        next(reader)

        for row in reader:

            blocks.append(row)

    # =========================================
    # CHECK IF EMPTY
    # =========================================

    if len(students) == 0:

        print("\nNo Students Found!")
        return

    if len(subjects) == 0:

        print("\nNo Subjects Found!")
        return

    if len(blocks) == 0:

        print("\nNo Blocks Found!")
        return

    # =========================================
    # SELECT SUBJECT
    # =========================================

    print("\n========== SUBJECT LIST ==========")

    for index, subject in enumerate(subjects):

        print(f"{index + 1}. {subject[0]} | Code: {subject[1]}")

    subject_choice = int(input("\nSelect Subject Number: "))

    selected_subject = subjects[subject_choice - 1]

    subject_name = selected_subject[0]

    # =========================================
    # SELECT BLOCK
    # =========================================

    print("\n========== BLOCK LIST ==========")

    for index, block in enumerate(blocks):

        print(f"{index + 1}. {block[0]} | {block[1]}")

    block_choice = int(input("\nSelect Block Number: "))

    selected_block = blocks[block_choice - 1]

    course = selected_block[0]
    block_name = selected_block[1]

    # =========================================
    # SELECT STUDENT
    # =========================================

    print("\n========== STUDENT LIST ==========")

    for index, student in enumerate(students):

        print(f"{index + 1}. {student[0]} | ID: {student[1]}")

    try:

        choice = int(input("\nSelect Student Number: "))

        selected_student = students[choice - 1]

        student_name = selected_student[0]
        student_id = selected_student[1]

        attendance = input("Enter Attendance (Present/Late/Absent): ")

        # =========================================
        # SAVE ATTENDANCE
        # =========================================

        with open("Attendance.csv", "a", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                subject_name,
                course,
                block_name,
                student_id,
                student_name,
                attendance
            ])

        print("\nAttendance Recorded Successfully!")

    except:

        print("Invalid Input!")