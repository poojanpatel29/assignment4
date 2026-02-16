from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models
import schemas

router = APIRouter()

@router.post("/teachers")
def create_teacher(
    teacher: schemas.CreateTeacherRequest,
    db: Session = Depends(get_db),
):
    existing = db.query(models.Teacher).filter(
        models.Teacher.email == teacher.email
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Teacher already exists")

    new_teacher = models.Teacher(
        name=teacher.name,
        email=teacher.email,
        department_id=teacher.department_id,
    )

    new_teacher.profile = models.TeacherProfile(
        qualification=teacher.profile.qualification,
        experience_years=teacher.profile.experience_years,
    )

    db.add(new_teacher)
    db.commit()
    db.refresh(new_teacher)

    return new_teacher


@router.get("/lazy/teachers/{id}", response_model=schemas.TeacherLazyResponse)
def get_teacher_lazy(id: int, db: Session = Depends(get_db)):
    teacher = db.query(models.Teacher).filter(
        models.Teacher.id == id
    ).first()

    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")

    return {
        "name": teacher.name,
        "department": teacher.department.name if teacher.department else None,
        "profile": teacher.profile,
    }
