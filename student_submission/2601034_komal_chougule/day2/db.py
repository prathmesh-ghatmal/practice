import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="HarshKomal@10",
        database="vac"
    )
    return connection