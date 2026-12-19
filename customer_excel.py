import os
import pandas as pd

file = "students.xlsx"

if not os.path.exists(file):

    data = {
        "ID": list(range(1, 31)),
        "Name": [
            "Arun", "Priya", "Kumar", "Meena", "Ravi",
            "Divya", "Karthik", "Anu", "Vijay", "Lakshmi",
            "Sanjay", "Kavya", "Hari", "Nila", "Manoj",
            "Deepa", "Surya", "Asha", "Rahul", "Pavi",
            "Siva", "Keerthi", "Bala", "Janani", "Dinesh",
            "Swathi", "Gokul", "Anitha", "Mohan", "Revathi"
        ],
        "Department": [
            "AI&DS", "CSE", "IT", "ECE", "EEE",
            "CSE", "AI&DS", "IT", "ECE", "EEE",
            "CSE", "IT", "AI&DS", "ECE", "EEE",
            "CSE", "IT", "AI&DS", "ECE", "EEE",
            "CSE", "IT", "AI&DS", "ECE", "EEE",
            "CSE", "IT", "AI&DS", "ECE", "EEE"
        ],
        "Age": [
            20, 21, 22, 20, 21, 22, 20, 21, 22, 20,
            21, 22, 20, 21, 22, 20, 21, 22, 20, 21,
            22, 20, 21, 22, 20, 21, 22, 20, 21, 22
        ]
    }

    pd.DataFrame(data, columns=columns).to_excel(file, index=False)
    print("30 student data Excel-la save aagiyullathu!")


def view():
    df = pd.read_excel(file)

    print("\n1. View single student")
    print("2. View all students")
    choice = input("Enter choice: ")

    if choice == "1":
        student_id = int(input("Enter student ID: "))
        student = df[df["ID"] == student_id]

        if student.empty:
            print("Not found!")
        else:
            print(student.to_string(index=False))

    elif choice == "2":
        print(df.to_string(index=False))
    else:
        print("Not found!")


def insert():
    df = pd.read_excel(file)
    student_id = int(input("Enter ID: "))

    if student_id in df["ID"].values:
        print("ID already exists!")
        return

    name = input("Enter Name: ")
    department = input("Enter Department: ")
    age = int(input("Enter Age: "))

    new_row = pd.DataFrame(
        [[student_id, name, department, age]],
        columns=columns
    )

    df = pd.concat([df, new_row], ignore_index=True)
    df.to_excel(file, index=False)
    print("Inserted successfully!")


def delete():
    df = pd.read_excel(file)
    student_id = int(input("Enter ID to delete: "))

    if student_id not in df["ID"].values:
        print("Not found!")
        return

    df = df[df["ID"] != student_id]
    df.to_excel(file, index=False)
    print("Deleted successfully!")


def update():
    df = pd.read_excel(file)
    student_id = int(input("Enter ID to update: "))

    if student_id not in df["ID"].values:
        print("Not found!")
        return

    print("\n1. Update Name")
    print("2. Update Age")
    print("3. Update Department")
    choice = input("Enter choice: ")

    if choice == "1":
        df.loc[df["ID"] == student_id, "Name"] = input("Enter new Name: ")
    elif choice == "2":
        df.loc[df["ID"] == student_id, "Age"] = int(input("Enter new Age: "))
    elif choice == "3":
        df.loc[df["ID"] == student_id, "Department"] = input(
            "Enter new Department: "
        )
    else:
        print("Not found!")
        return

    df.to_excel(file, index=False)
    print("Updated successfully!")


try:
    create_excel()
    print("Excel file location:", file)

    while True:
        print("\n1. View  2. Insert  3. Delete  4. Update  5. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            view()
        elif choice == "2":
            insert()
        elif choice == "3":
            delete()
        elif choice == "4":
            update()
        elif choice == "5":
            break
        else:
            print("Not found!")

except Exception as error:
    print("Error:", error)