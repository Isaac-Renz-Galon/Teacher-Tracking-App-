from create_files import create_files
from register import login, start
from add import add
from set import status
from generate import reports

# CSV FILES
create_files()

# register and login
start()

# MAIN MENU
while True:

    print("===================================""\n")
    print("     ====    MAIN MENU    ====     ""\n")
    print("===================================""\n")
    print("1. Add Blocks, Subjects, Students")
    print("2. Set Status")
    print("3. Generate Reports")
    print("4. Exit")

    choice = input("Enter Choice: ")

    # add blocks, subjects, students
    if choice == "1":

        add()

    # set status
    elif choice == "2":

        status()

    # generate reports
    elif choice == "3":

        reports()

    # EXIT
    elif choice == "4":

        print("\nProgram Ended.")
        break

    else:

        print("Invalid Choice!")