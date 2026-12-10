
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="0102",
    database="college_db"
)

def get_connection():
    return connection
