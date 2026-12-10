import mysql.connector

connection=mysql.connector.connect(host="localhost",
                                   user="root",
                                   password="root",
                                   database="VAO")

print("database connected successfully")

cursor=connection.cursor()
query=""" INSERT INTO Students (name, email, course)  VALUES (%s, %s, %s)"""
values=("Rahul","rahul@gmail.com","MCA")
cursor.execute(query,values)
connection.commit()
print("student inserted successfully")