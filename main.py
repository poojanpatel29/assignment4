from fastapi import FastAPI
from database import Base, engine
from routers import departments, teachers, students, courses, enrollments

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Academic Management System API")

app.include_router(departments.router)
app.include_router(teachers.router)
app.include_router(students.router)
app.include_router(courses.router)
app.include_router(enrollments.router)


@app.get("/")
def root():
    return {"message": "Academic Management System Running"}
