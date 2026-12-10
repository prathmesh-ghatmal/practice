import mysql.connector
connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="sql@7314",
    database="college_db"
)
print("Database connected successfully")
cursor = connection.cursor()

query = """
INSERT INTO student(s_id, sName, roll_no)
values(%s,%s,%s)
"""
values= (1,"Rahul",40)
cursor.execute(query, values)

connection.commit()

print("student inserted successfully")