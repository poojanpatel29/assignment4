from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models
import schemas


router = APIRouter()


@router.post("/courses")
def create_course(
    course: schemas.CreateCourseRequest,
    db: Session = Depends(get_db),
):
    existing = db.query(models.Course).filter(
        models.Course.title == course.title
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Course already exists")

    new_course = models.Course(**course.dict())
    db.add(new_course)
    db.commit()
    db.refresh(new_course)

    return new_course


@router.get("/lazy/courses/{id}", response_model=schemas.CourseLazyResponse)
def get_course_lazy(id: int, db: Session = Depends(get_db)):
    course = db.query(models.Course).filter(
        models.Course.id == id
    ).first()

    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    return {
        "course": course.title,
        "students": [
            e.student.name for e in course.enrollments
        ],
    }
