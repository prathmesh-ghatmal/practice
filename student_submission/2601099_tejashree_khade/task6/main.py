
from fastapi import FastAPI
from mysql import connector

app = FastAPI()

# Database Connection
connection = connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="clg_db"
)

print("Database Connected Successfully")


# Delete Student By Name
@app.delete("/student/{name}")
def delete_student(name: str):

    cursor = connection.cursor()

    query = "DELETE FROM student WHERE student_name=%s"

    values = (name,)

    cursor.execute(query, values)

    connection.commit()

    if cursor.rowcount == 0:
        cursor.close()
        return {"Message": "Student Not Found"}

    cursor.close()

    return {"Message": "Student Deleted Successfully"}
