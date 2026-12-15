
from fastapi import FastAPI
from pydantic import BaseModel
from mysql import connector

class Student(BaseModel):
    student_name: str
    age: int
    course: str
    city: str

app = FastAPI()



# MySQL Database Connection
connection = connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="clg_db"
)

print("Database Connected Successfully")

# Update Student By Name
@app.put("/student/{name}")
def update_student(name: str, data: Student):

    cursor = connection.cursor()

    query = """
    UPDATE student
    SET student_name=%s, age=%s, course=%s, city=%s
    WHERE student_name=%s
    """

    values = (
        data.student_name,
        data.age,
        data.course,
        data.city,
        name
    )

    cursor.execute(query, values)

    connection.commit()

    cursor.close()

    return {"Message": "Student Updated Successfully"}


