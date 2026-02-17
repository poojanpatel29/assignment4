from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models
import schemas

router = APIRouter()

@router.post("/enrollments")
def enroll_student(
    enrollment: schemas.EnrollStudentRequest,
    db: Session = Depends(get_db),
):
    existing = db.query(models.Enrollment).filter(
        models.Enrollment.student_id == enrollment.student_id,
        models.Enrollment.course_id == enrollment.course_id,
        models.Enrollment.semester == enrollment.semester,
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Duplicate enrollment for same semester",
        )

    new_enrollment = models.Enrollment(**enrollment.model_dump())
    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    return new_enrollment
