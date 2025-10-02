from models import Student
from fastapi import FastAPI
import json
import os

app = FastAPI()

FILE_NAME = "studnets.json"

if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as file:
        json.dump([], file)

@app.post("/students/")
def create_student(student: Student):
    with open(FILE_NAME, "r") as file:
        data = json.load(file)

    data.append(student.dict())

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

    return {"message": "Student qo'shildi!", "student": student}