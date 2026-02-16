from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models
import schemas

router = APIRouter()

@router.post("/departments")
def create_department(
    department: schemas.CreateDepartmentRequest,
    db: Session = Depends(get_db),
):
    existing = db.query(models.Department).filter(
        models.Department.name == department.name
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Department already exists")

    new_department = models.Department(name=department.name)
    db.add(new_department)
    db.commit()
    db.refresh(new_department)

    return new_department


@router.get("/lazy/departments/{id}", response_model=schemas.DepartmentResponse)
def get_department(id: int, db: Session = Depends(get_db)):
    department = db.query(models.Department).filter(
        models.Department.id == id
    ).first()

    if not department:
        raise HTTPException(status_code=404, detail="Department not found")

    return {
        "department": department.name,
        "teachers": department.teachers,
    }
