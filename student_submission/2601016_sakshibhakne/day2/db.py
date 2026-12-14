import mysql.connector

connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "123",
    database = "college1"
)

print("database connected successfully")

cursor = connection.cursor()
query ="""
insert into students(name,email)
values(%s,%s)
"""
values = ("sakshi","sakshibhakneee@gmail.com")
cursor.execute(query,values)
connection.commit()
print("student inserted successfully.")


