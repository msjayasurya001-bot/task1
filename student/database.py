import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="s1u2r3y4a5@12345",
    database="student_db"
)

cur = con.cursor()

print("MySQL Connected Successfully!")