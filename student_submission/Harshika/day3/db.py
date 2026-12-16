import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="H@29_chho",
    database="students"
)
def get_connection():
    return connection