from fastapi import FastAPI
import mysql.connector

app = FastAPI()

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Rakhi@28",
    database="clg_db"
)

@app.delete("/student/{id}")
def delete_student(id: int):
    cursor = connection.cursor()

    query = "DELETE FROM students WHERE id = %s"

    cursor.execute(query, (id,))
    connection.commit()

    cursor.close()

    return {"message": "Student deleted successfully"}