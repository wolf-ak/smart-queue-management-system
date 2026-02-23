from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Department, Token
from schemas import TokenCreate

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/generate")
def generate_token(data: TokenCreate, db: Session = Depends(get_db)):
    department = db.query(Department).filter(
        Department.id == data.department_id
    ).first()

    if not department:
        return {"error": "Department not found"}

    if department.is_paused:
        return {"error": "Department is currently paused"}

    department.current_token_number += 1

    new_token = Token(
        department_id=department.id,
        token_number=department.current_token_number
    )

    db.add(new_token)
    db.commit()
    db.refresh(new_token)

    return {
        "message": "Token generated successfully",
        "token_number": new_token.token_number,
        "department": department.name
    }