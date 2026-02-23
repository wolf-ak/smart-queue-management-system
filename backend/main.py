from fastapi import FastAPI
from database import engine, Base
import models  # important: this registers the models
from database import SessionLocal
from models import Department
from fastapi import Depends
from sqlalchemy.orm import Session
app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Queue System API Running"}
@app.get("/departments")
def get_departments(db: Session = Depends(get_db)):
    departments = db.query(Department).all()
    return departments

def seed_departments():
    db = SessionLocal()
    if db.query(Department).count() == 0:
        dept1 = Department(name="General")
        dept2 = Department(name="Cardiology")
        db.add_all([dept1, dept2])
        db.commit()
    db.close()

seed_departments()