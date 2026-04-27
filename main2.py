from fastapi import FastAPI
from pydantic import BaseModel,Field

app=FastAPI()


class Student(BaseModel):
    name: str=Field(min_length=4,max_length=100)
    age: int= Field(gt=5,lt=151)
    city:str=Field(default="unknown",max_length=50)
    email:str=Field(min_length=100)

@app.post("/students",status_code=201)
def student(student: Student):
    return{
        "id":1,
        "name":student.name,
        "age":student.age,
        "city":student.city,
        "email":student.email


    }

