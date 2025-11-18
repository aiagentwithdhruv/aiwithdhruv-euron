from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def test():
    return {"Message": "Hello World!"}

@app.get("/Sudh/test/dsft/fsdfs")
def test1():
    return "MY Name is Dhruv I tach and implment AI"

students = {1:"Dhruv", 2:"Tomar" , 3:"India"}

@app.get("/students")
def get_students():
    return students

@app.get("/students/{stud_id}")
def students_search(stud_id:int):
    return {"id":stud_id, "name":students[stud_id]}

#add data into dictionary

@app.get("/add_student")
def add_student(stud_id:int,name:str):
    students[stud_id] = name
    return students

@app.post("/add_student_diff")
def add_student_diff():
    students['new_id'] = "new_name"

    return students

"""from pydantic import Basemodel

class newdata(Basemodel):
    stud_id:int
    name:str"""

@app.post("/add_student_new_value")
def add_student_new_value(newdata:dict):
    students[newdata.stud_id] = newdata.name
    return students