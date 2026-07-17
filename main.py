from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

import models
import schemas
import crud

from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Management System")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"message": "Student Management System API"}

@app.get("/students")
def read_students(db: Session = Depends(get_db)):
    return crud.get_students(db)

@app.post("/students")
def add_student(student: schemas.StudentCreate,
                db: Session = Depends(get_db)):
    return crud.create_student(db, student)