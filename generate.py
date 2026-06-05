import csv

def reports():

    while True:

        print("\n========== REPORT MENU ==========")
        print("1. View Subjects")
        print("2. View Blocks")
        print("3. View Students")
        print("4. View Attendance")
        print("5. Back")

        choice = input("Enter Choice: ")

        # SUBJECT REPORT
        if choice == "1":

            print("\n===== SUBJECT REPORT =====")

            with open("Subjects.csv", "r") as file:

                reader = csv.reader(file)

                for row in reader:

                    print(row)

        # BLOCK REPORT
        elif choice == "2":

            print("\n===== BLOCK REPORT =====")

            with open("Blocks.csv", "r") as file:

                reader = csv.reader(file)

                for row in reader:

                    print(row)

        # STUDENT REPORT
        elif choice == "3":

            print("\n===== STUDENT REPORT =====")

            with open("Students.csv", "r") as file:

                reader = csv.reader(file)

                for row in reader:

                    print(row)

        # ATTENDANCE REPORT
        elif choice == "4":

            print("\n===== ATTENDANCE REPORT =====")

            with open("Attendance.csv", "r") as file:

                reader = csv.reader(file)

                for row in reader:

                    print(row)

        # BACK
        elif choice == "5":

            break

        else:

            print("Invalid Choice!")