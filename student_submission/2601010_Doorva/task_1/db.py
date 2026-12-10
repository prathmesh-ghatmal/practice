import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="doorva2104",
        database="company1"
    )

    return connection
