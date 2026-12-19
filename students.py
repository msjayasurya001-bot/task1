import os
import pandas as pd

file = "students.xlsx"30
columns = ["ID", "Name", "Department", "Age"]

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
    print(" students data created successfully!")


def view():
    df = pd.read_excel(file)

    print("\n1. View single student")
    print("2. View all students")
    choice = input("Enter choice: ")

    if choice == "1":
        try:
            student_id = int(input("Enter student ID: "))
        except ValueError:
            print("Valid ID enter !")
            return

        student = df[df["ID"] == student_id]

        if student.empty:
            print("Not found!")
        else:
            print(student.to_string(index=False))

    elif choice == "2":
        if df.empty:
            print("Not found!")
        else:
            print(df.to_string(index=False))

    else:
        print("Not found!")


def insert():
    df = pd.read_excel(file)
    df["ID"] = pd.to_numeric(df["ID"], errors="coerce")

    try:
        sid = int(input("Enter ID: "))
        age = int(input("Enter Age: "))
    except ValueError:
        print("ID and Age must be numbers!")
        return

    if sid in df["ID"].values:
        print("ID already exists!")
        return

    name = input("Enter Name: ")
    department = input("Enter Department: ")

    new = pd.DataFrame(
        [[sid, name, department, age]],
        columns=columns
    )

    df = pd.concat([df, new], ignore_index=True)
    df.to_excel(file, index=False)
    print("Inserted successfully!")

def delete():
    df = pd.read_excel(file)

    try:
        student_id = int(input("Enter ID to delete: "))
    except ValueError:
        print("Valid ID enter ")
        return

    if student_id not in df["ID"].values:
        print("Not found!")
        return

    df = df[df["ID"] != student_id]
    df.to_excel(file, index=False)
    print("Deleted successfully!")


def update():
    df = pd.read_excel(file)

    try:
        student_id = int(input("Enter ID to update: "))
    except ValueError:
        print("Enter valid ID!")
        return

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
        try:
            new_age = int(input("Enter new Age: "))
        except ValueError:
            print("Enter valid Age!")
            return

        df.loc[df["ID"] == student_id, "Age"] = new_age

    elif choice == "3":
        df.loc[df["ID"] == student_id, "Department"] = input(
            "Enter new Department: "
        )

    else:
        print("Not found!")
        return

    df.to_excel(file, index=False)
    print("Updated successfully!")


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
        print("Program closed.")
        break
    else:
        print("Not found!")