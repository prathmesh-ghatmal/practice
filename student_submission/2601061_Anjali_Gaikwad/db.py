import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    port = 3306,
    user="root",
    password="qwerty",
    database="College"
)


print("Database connected successfully!")

print("db connected")

# print(connection.is_connected())

cursor=connection.cursor()

query="""
insert into student(name,email,cource) values(%s,%s,%s)"""

values=("Anjali","Anjali@.com","Partur")

cursor.execute(query,values)
# print(cursor.fetchone())
connection.commit()

print("student record updated")




