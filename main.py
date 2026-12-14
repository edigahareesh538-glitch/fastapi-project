
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


# GET APIs
@app.get("/")
def home():
    return {"message": "Hello Hareesh"}


@app.get("/age")
def age():
    return {"age": 20}


@app.get("/student")
def student():
    return {
        "name": "Hareesh",
        "age": 20,
        "course": "Python for AI"
    }


# Pydantic Model
class Student(BaseModel):
    name: str
    age: int = Field(ge=18)
    branch: str


# POST API
@app.post("/create-student")
def create_student(student: Student):
    return {
        "message": "Student created successfully",
        "student": student
    }
