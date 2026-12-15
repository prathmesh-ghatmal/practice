from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector
app = FastAPI()#object

connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "123",
    database = "college1"
)

class input(BaseModel):
    name:str
    email:EmailStr

@app.get("/health")
def health():
    return{
        "message" : "Everything is fine"
    }
@app.post("/insert")
def insert(data:input):
    return{
        "result":data.name+" "+data.email+" "
    }
@app.post("/delete")
def delete(name:str):
    return{
        "message":"id deleted",
        "name":name
    }
#read:
@app.get("/students")
def get_students():
    cursor = connection.cursor(dictionary =True)
    cursor.execute("select*from students")
    students = cursor.fetchall()
    cursor.close()
    return students
#update:
@app.put("/students/{id}")
def update_students(id:int,student:input):
    cursor = connection.cursor()
    query = """
    UPDATE students
    SET name = %s, email = %s
    WHERE id = %s
    """
    values = (
        student.name,
        student.email,
        id
    )
    cursor.execute(query,values)
    connection.commit()

    updated_rows = cursor.rowcount
    cursor.close()
    return {
        "message": "Student updated successfully",
        "updated_rows": updated_rows
    }
@app.delete("/students/{id}")
def delete_students(id:int):
    cursor = connection.cursor()
    cursor.execute(
        "DELETE FROM students WHERE id = %s",
        (id,)
    )
    connection.commit()
    delete_rows = cursor.rowcount
    cursor.close()
    return{
        "message":"students deleted sucessfully",
        "deleted_row":delete_rows
    }