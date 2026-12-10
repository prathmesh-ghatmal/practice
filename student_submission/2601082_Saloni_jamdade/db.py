import mysql.connector

connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Harry@7016",
    database="fastapiprac"
)

print("db connected")
# print(connection.is_connected())

cursor=connection.cursor()

# query="""
# insert into student(name,email,cource) values(%s,%s,%s)"""

# values=("Sae","saejamdade7@gmail.com","mca")

# cursor.execute(query,values)
print(cursor.fetchone())
connection.commit()

print("student record updated")