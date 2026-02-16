from pydantic import BaseModel, EmailStr
from typing import Optional, List


# ---------------- REQUEST MODELS ----------------


class CreateDepartmentRequest(BaseModel):
    name: str


class CreateTeacherProfileRequest(BaseModel):
    qualification: str
    experience_years: int


class CreateTeacherRequest(BaseModel):
    name: str
    email: EmailStr
    department_id: Optional[int] = None
    profile: CreateTeacherProfileRequest


class CreateStudentRequest(BaseModel):
    name: str
    email: EmailStr


class CreateCourseRequest(BaseModel):
    title: str
    credits: int


class EnrollStudentRequest(BaseModel):
    student_id: int
    course_id: int
    semester: int


# ---------------- RESPONSE MODELS ----------------


class TeacherProfileResponse(BaseModel):
    qualification: Optional[str]
    experience_years: Optional[int]

    class Config:
        from_attributes = True


class TeacherLazyResponse(BaseModel):
    name: str
    department: Optional[str]
    profile: Optional[TeacherProfileResponse]


class CourseInfoResponse(BaseModel):
    title: str
    semester: int


class StudentLazyResponse(BaseModel):
    student: str
    courses: List[CourseInfoResponse]


class CourseLazyResponse(BaseModel):
    course: str
    students: List[str]


class TeacherBasicResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        from_attributes = True


class DepartmentResponse(BaseModel):
    department: str
    teachers: List[TeacherBasicResponse]


class StudentResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        from_attributes = True
