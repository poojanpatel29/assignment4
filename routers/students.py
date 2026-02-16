from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from database import get_db
import models
import schemas

router = APIRouter()

@router.post("/students")
def create_student(
    student: schemas.CreateStudentRequest,
    db: Session = Depends(get_db),
):
    existing = db.query(models.Student).filter(
        models.Student.email == student.email
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Student already exists")

    new_student = models.Student(**student.dict())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


@router.get("/lazy/students/{id}", response_model=schemas.StudentLazyResponse)
def get_student_lazy(id: int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(
        models.Student.id == id
    ).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return {
        "student": student.name,
        "courses": [
            {
                "title": e.course.title,
                "semester": e.semester,
            }
            for e in student.enrollments
        ],
    }


@router.get("/students", response_model=List[schemas.StudentResponse])
def filter_students(
    semester: Optional[int] = Query(None),
    db: Session = Depends(get_db),
):
    if semester is None:
        return db.query(models.Student).all()

    return (
        db.query(models.Student)
        .join(models.Enrollment)
        .filter(models.Enrollment.semester == semester)
        .all()
    )
