from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from models import Student,Course,Enrollment
from schemas.students import StudentCreate,StudentUpdate,StudentResponse
from schemas.joins import (StudentCourseResponse, StudentEnrollmentResponse)
from sqlalchemy.exc import IntegrityError
from database import get_db
router=APIRouter()
@router.post("/", response_model=StudentResponse, status_code=201)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):

    # Check whether email already exists
    existing_student = db.query(Student).filter(
        Student.email == student.email
    ).first()

    if existing_student:

        raise HTTPException(
            status_code=400,
            detail="Student email already exists"
        )

    # Create student object
    new_student = Student(
        name=student.name,
        email=student.email,
        phone=student.phone,
        city=student.city
    )

    # Save to database
    db.add(new_student)
    db.commit()

    # Get generated ID and other values
    db.refresh(new_student)

    return new_student
#api for get students
@router.get("/", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):

    students = db.query(Student).all()

    return students
#api for student by id
@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student
#api for PUT – Replace entire student by stu_id
@router.put("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student_data: StudentCreate,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    existing = db.query(Student).filter(
        Student.id != student_id,
        (Student.email == student_data.email) |
        (Student.phone == student_data.phone)
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Email or phone already exists"
        )

    student.name = student_data.name
    student.email = student_data.email
    student.phone = student_data.phone
    student.city = student_data.city

    try:
        db.commit()
        db.refresh(student)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Duplicate student details")

    return student
#api for PATCH – Update selected fields bu student_id
@router.patch("/{student_id}", response_model=StudentResponse)
def patch_student(
    student_id: int,
    student_data: StudentUpdate,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    update_data = student_data.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No fields provided for update"
        )

    for field, value in update_data.items():
        if value is None:
            raise HTTPException(
                status_code=400,
                detail=f"{field} cannot be null"
            )

        setattr(student, field, value)

    try:
        db.commit()
        db.refresh(student)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Email or phone already exists"
        )

    return student
#api for deleting a student by id
@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    enrollment = db.query(Enrollment).filter(
        Enrollment.student_id == student_id
    ).first()

    if enrollment:
        raise HTTPException(
            status_code=400,
            detail="Cannot delete student. Student has enrollments."
        )

    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully"}
#api for Get courses of one student by their id
@router.get(
    "/{student_id}/courses",
    response_model=list[StudentCourseResponse]
)
def get_student_courses(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    results = db.query(
        Student.id.label("student_id"),
        Student.name.label("student_name"),
        Course.id.label("course_id"),
        Course.course_name.label("course_name")
    ).join(
        Enrollment, Student.id == Enrollment.student_id
    ).join(
        Course, Enrollment.course_id == Course.id
    ).filter(
        Student.id == student_id
    ).all()

    return [
        StudentCourseResponse(**dict(row._mapping))
        for row in results
    ]