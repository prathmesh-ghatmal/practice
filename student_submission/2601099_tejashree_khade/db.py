import mysql.connector

connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="clg_db"
)
print("Database Connected Sucessfully")

cursor=connection.cursor()

query="""
Insert into student(student_name,age,course,city)Values(%s,%s,%s,%s)
"""
values=("Tejashree",22,"MCA","Pune")
cursor.execute(query,values)
connection.commit()
print("Student Inserted Successfully")