from fastapi import FastAPI
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI()

db_url = "postgresql://neondb_owner:npg_EFZ2mR6DeQvN@ep-long-mode-ahrvafmo-pooler.c-3.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

class Student(BaseModel):
    id: int
    name: str
    age: int

def get_connection_url(db_url: str):
    conn = psycopg2.connect(db_url, cursor_factory=RealDictCursor)
    return conn

def save_studnet_to_file(data):
    with open("student.txt","a") as f:
        f.write(f"{data.id}, {data.name},{data.age}\n")

@app.post("/students")
def create_student(stud: Student):
    save_studnet_to_file(stud)
    return {"Message": "Student data saved succesfully"}

@app.post("/students/db/insert")
def store_student_in_db(student: Student):
    conn = get_connection_url(db_url)
    cursor = conn.cursor()
    insert_query = "INSERT INTO students (id, name, age) VALUES (%s, %s, %s)"
    cursor.execute(insert_query, (student.id, student.name, student.age))
    conn.commit()
    cursor.close()
    conn.close()

