import mysql.connector

connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "123",
    database = "college_db"
)

print("database connected successfully")

cursor = connection.cursor()
query ="""
insert into students(name,email,course)
values(%s,%s,%s)
"""
values = ("sakshi","sakshibhakne@gmail.com","python")
cursor.execute(query,values)
connection.commit()
print("student inserted successfully.")
