# test.py  <- used by uvicorn: python -m uvicorn test:app --reload --port 8000
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI(title="Students API")

# <-- change to your DB URL if needed -->
db_url = "postgresql://neondb_owner:npg_EFZ2mR6DeQvN@ep-long-mode-ahrvafmo-pooler.c-3.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"


class Student(BaseModel):
    id: int
    name: str
    age: int


class StudentUpdate(BaseModel):
    id: int
    name: Optional[str] = None
    age: Optional[int] = None


class StudentId(BaseModel):
    id: int


def get_connection_url(url: str):
    # simple helper - raises exception if connection fails (we let FastAPI show 500)
    return psycopg2.connect(url, cursor_factory=RealDictCursor)


def save_student_to_file(data: Student):
    with open("student.txt", "a") as f:
        f.write(f"{data.id}, {data.name}, {data.age}\n")


@app.post("/students", summary="Create Student (file)")
def create_student(stud: Student):
    save_student_to_file(stud)
    return {"message": "Student saved to file"}


@app.post("/students/db/insert", summary="Insert student into DB")
def store_student_in_db(student: Student):
    conn = None
    try:
        conn = get_connection_url(db_url)
        cur = conn.cursor()
        cur.execute("INSERT INTO students (id, name, age) VALUES (%s, %s, %s)",
                    (student.id, student.name, student.age))
        conn.commit()
        return {"message": "Student inserted", "rows": cur.rowcount}
    except psycopg2.IntegrityError as e:
        if conn:
            conn.rollback()
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        if conn:
            conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if conn:
            cur.close()
            conn.close()


@app.post("/students/db/update", summary="Update student in DB")
def update_student_in_db(payload: StudentUpdate):
    conn = None
    try:
        conn = get_connection_url(db_url)
        cur = conn.cursor()

        updates = []
        params = []
        if payload.name is not None:
            updates.append("name = %s")
            params.append(payload.name)
        if payload.age is not None:
            updates.append("age = %s")
            params.append(payload.age)

        if not updates:
            raise HTTPException(status_code=400, detail="No fields provided to update")

        params.append(payload.id)
        sql = f"UPDATE students SET {', '.join(updates)} WHERE id = %s"
        cur.execute(sql, tuple(params))
        if cur.rowcount == 0:
            conn.rollback()
            raise HTTPException(status_code=404, detail="Student not found")
        conn.commit()
        return {"message": "Student updated", "updated_rows": cur.rowcount}
    except HTTPException:
        raise
    except Exception as e:
        if conn:
            conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if conn:
            cur.close()
            conn.close()


@app.post("/students/db/delete", summary="Delete student from DB")
def delete_student_in_db(payload: StudentId):
    conn = None
    try:
        conn = get_connection_url(db_url)
        cur = conn.cursor()
        cur.execute("DELETE FROM students WHERE id = %s", (payload.id,))
        if cur.rowcount == 0:
            conn.rollback()
            raise HTTPException(status_code=404, detail="Student not found")
        conn.commit()
        return {"message": "Student deleted", "deleted_rows": cur.rowcount}
    except HTTPException:
        raise
    except Exception as e:
        if conn:
            conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if conn:
            cur.close()
            conn.close()