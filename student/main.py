from database import con, cur
from data import data

cur.executemany(
    "INSERT IGNORE INTO students VALUES (%s, %s, %s, %s)",
    data
)

con.commit()
print("Student Details Inserted Successfully!")
def view():

    print("\n1. View All")
    print("2. View Single")

    ch = input("Enter Choice: ")

    if ch == "1":

        cur.execute("SELECT * FROM students")

        rows = cur.fetchall()

        for row in rows:
            print(row)

    elif ch == "2":

        sid = int(input("Enter Student ID: "))

        cur.execute(
            "SELECT * FROM students WHERE ID=%s",
            (sid,)
        )

        result = cur.fetchone()

        if result:
            print(result)
        else:
            print("Student Not Found!")

    else:
        print("Invalid Choice!")
def insert():

    sid = int(input("Enter ID: "))

    cur.execute(
        "SELECT * FROM students WHERE ID=%s",
        (sid,)
    )

    if cur.fetchone():
        print("ID Already Exists")
        return

    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    age = int(input("Enter Age: "))

    cur.execute(
        "INSERT INTO students VALUES (%s, %s, %s, %s)",
        (sid, name, dept, age)
    )

    con.commit()

    print("Student Inserted Successfully!")
def update():

    sid = int(input("Enter Student ID: "))

    cur.execute(
        "SELECT * FROM students WHERE ID=%s",
        (sid,)
    )

    if not cur.fetchone():
        print("Student Not Found")
        return

    print("\n1. Update Name")
    print("2. Update Department")
    print("3. Update Age")

    ch = input("Enter Choice: ")

    if ch == "1":

        name = input("Enter New Name: ")

        cur.execute(
            "UPDATE students SET Name=%s WHERE ID=%s",
            (name, sid)
        )

    elif ch == "2":

        dept = input("Enter New Department: ")

        cur.execute(
            "UPDATE students SET Department=%s WHERE ID=%s",
            (dept, sid)
        )

    elif ch == "3":

        age = int(input("Enter New Age: "))

        cur.execute(
            "UPDATE students SET Age=%s WHERE ID=%s",
            (age, sid)
        )

    else:
        print("Invalid Choice")
        return

    con.commit()

    print("Student Updated Successfully!")
def delete():

    sid = int(input("Enter Student ID: "))

    cur.execute(
        "DELETE FROM students WHERE ID=%s",
        (sid,)
    )

    con.commit()

    if cur.rowcount > 0:
        print("Student Deleted Successfully!")
    else:
        print("Student Not Found")
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")

    print("1. View Student")
    print("2. Insert Student")
    print("3. Delete Student")
    print("4. Update Student")
    print("5. Exit")

    ch = input("Enter Your Choice: ")

    if ch == "1":
        view()

    elif ch == "2":
        insert()

    elif ch == "3":
        delete()

    elif ch == "4":
        update()

    elif ch == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")

cur = con.cursor(buffered=True)
con.close()