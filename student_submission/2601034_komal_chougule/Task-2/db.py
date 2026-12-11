import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="HarshKomal@10",
        database="vac"
    )
    return connection