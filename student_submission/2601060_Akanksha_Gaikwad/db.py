
import mysql.connector

connect = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sonu@1234",
    database="valueadded"
)

print("Database Connected Successfully")

cursor = connect.cursor()

query = """
INSERT INTO Student(name, email, course)
VALUES (%s, %s, %s)
"""

values = ("Rahul", "rahul30@gmail.com", "MCA")

cursor.execute(query, values)

connect.commit()

print("Student Added Successfully")

cursor.close()
connect.close()
