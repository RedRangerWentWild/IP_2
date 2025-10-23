import csv

# Define global variables
student_fields = ['roll', 'name', 'age', 'email', 'phone']
student_database = "/Users/aadikalra/OSS-Eng/p1/opensox-revamp/components/DCODEH1/oss-23/opensox-frontend/app/camp-org/Hacktober/Algo-DS-Hub-for-Hacktoberfest/HacktoberFest/Algo-DS-Hub-for-Hacktoberfest/algorithms/tree/traversal/java/helloJIII/D2/code-snippets/jj/love-leetcode-frontend/src/components/kk/love-leetcode-frontend/src/components/hij/C-Language-Programs/d3/C-Language-Programs/Sudkou_Solver/kl/C-Language-Programs/Recursion/D8/C-Language-Programs/math/IP2/student_database.csv"


def display_menu():
    print("\n----- Student Management System -----")
    print("1. Add New Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")


def add_student():
    global student_database
    student_data = []

    while True:
        roll = input("Enter Roll No.: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        email = input("Enter Email: ")
        phone = input("Enter Phone: ")

        student_data.append([roll, name, age, email, phone])

        more = input("Add another student? (y/n): ")
        if more.lower() != 'y':
            break

    with open(student_database, "a", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerows(student_data)

    print("Student(s) added successfully!")


def view_students():
    global student_fields
    global student_database

    print("\n--- Student Records ---")
    with open(student_database, "r", newline="") as csv_file:
        reader = csv.reader(csv_file)
        print('\t'.join(student_fields))
        print("-" * 60)
        for row in reader:
            print('\t'.join(row))

    input("Press any key to continue...")


def search_student():
    global student_fields
    global student_database

    search_roll = input("Enter roll number to search: ")
    student_found = False

    with open(student_database, "r", newline="") as csv_file:
        reader = csv.reader(csv_file)
        print('\t'.join(student_fields))
        for row in reader:
            if not row:  # skip empty rows
             continue
            if row[0] == search_roll:
             print('\t'.join(row))
             student_found = True


    if not student_found:
        print("Roll number not found in database!")

    input("Press any key to continue...")


def update_student():
    global student_fields
    global student_database

    update_roll = input("Enter roll number to update: ")
    updated_data = []
    student_found = False

    with open(student_database, "r", newline="") as csv_file:
        reader = csv.reader(csv_file)
        for row in reader:
            if row[0] == update_roll:
                student_found = True
                print("Current details:", '\t'.join(row))
                row[1] = input("Enter new name: ")
                row[2] = input("Enter new age: ")
                row[3] = input("Enter new email: ")
                row[4] = input("Enter new phone: ")
            updated_data.append(row)

    if student_found:
        with open(student_database, "w", newline="") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerows(updated_data)
        print("Student record updated successfully!")
    else:
        print("Roll No. not found in database!")

    input("Press any key to continue...")


def delete_student():
    global student_fields
    global student_database

    delete_roll = input("Enter roll number to delete: ")
    updated_data = []
    student_found = False

    with open(student_database, "r", newline="") as csv_file:
        reader = csv.reader(csv_file)
        for row in reader:
            if row[0] == delete_roll:
                student_found = True
            else:
                updated_data.append(row)

    if student_found:
        with open(student_database, "w", newline="") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerows(updated_data)
        print("Record deleted successfully!")
    else:
        print("Roll No. not found in database!")

    input("Press any key to continue...")


def main():
    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
