from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session
from database import engine, base, SessionLocal
from models import Student,Course,Enrollment
from schemas.students import StudentCreate,StudentUpdate,StudentResponse
from schemas.courses import CourseCreate,CourseUpdate,CourseResponse
from schemas.enrolls import EnrollmentCreate,EnrollmentUpdate,EnrollmentResponse
from schemas.joins import (StudentCourseResponse, StudentEnrollmentResponse)
from sqlalchemy.exc import IntegrityError
from routers import student as student
from routers import course as course
from routers import enroll as enroll
app = FastAPI()

app.include_router(student.router,prefix='/students',tags=['Student'])
app.include_router(course.router,prefix='/courses',tags=['Course'])
app.include_router(enroll.router,prefix='/enrollments',tags=['Enrollment'])

base.metadata.create_all(bind=engine)


@app.get('/')
def Home():
    return {"message:I am FastAPI base route."}
