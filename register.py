import csv
import os

# Csv

if not os.path.exists("teachers.csv"):

    with open("teachers.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Username", "Password"])

# REGISTER

def register():

    print("\n========== REGISTER ==========")

    username = input("Create Username: ")
    password = input("Create Password: ")

    with open("teachers.csv", "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([username, password])

    print("\nRegistration Successful!")

# LOGIN

def login():

    print("\n========== LOGIN ==========")

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    found = False

    with open("teachers.csv", "r") as file:

        reader = csv.reader(file)

        next(reader)

        for row in reader:

            if username == row[0] and password == row[1]:

                found = True
                break

    if found:

        print("\nLogin Successful!")
        print("Welcome,", username)

        return True

    else:

        print("\nInvalid Username or Password")

        return False

# START MENU

def start():

    while True:

        print("\n===================================")
        print("   TEACHER TRACKING APPLICATION")
        print("===================================")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter Choice: ")

        # REGISTER
        if choice == "1":

            register()

        # LOGIN
        elif choice == "2":

            success = login()

            if success:

                break

        # EXIT
        elif choice == "3":

            print("\nProgram Ended.")
            exit()

        else:

            print("Invalid Choice!")