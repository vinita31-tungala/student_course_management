from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Course, Student, Enrollment
from schemas.courses import CourseCreate, CourseUpdate, CourseResponse
from schemas.joins import StudentEnrollmentResponse

router = APIRouter()
#api for creating a course
@router.post("/", response_model=CourseResponse, status_code=201)
def create_course(
    course: CourseCreate,
    db: Session = Depends(get_db)
):

    new_course = Course(
        course_name=course.course_name,
        fee=course.fee
    )

    db.add(new_course)
    db.commit()
    db.refresh(new_course)

    return new_course
#api for get all the courses
@router.get("/", response_model=list[CourseResponse])
def get_courses(db: Session = Depends(get_db)):

    courses = db.query(Course).all()

    return courses
#api for get course by course_id
@router.get("/{course_id}", response_model=CourseResponse)
def get_course(course_id: int, db: Session = Depends(get_db)):

    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    return course
#api for replacing entire course by id
@router.put("/{course_id}", response_model=CourseResponse)
def update_course(
    course_id: int,
    course_data: CourseCreate,
    db: Session = Depends(get_db)
):

    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    course.course_name = course_data.course_name
    course.fee = course_data.fee

    db.commit()
    db.refresh(course)

    return course
#api for updating courses by course_id
@router.patch("/{course_id}", response_model=CourseResponse)
def patch_course(
    course_id: int,
    course_data: CourseUpdate,
    db: Session = Depends(get_db)
):

    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    update_data = course_data.model_dump(exclude_unset=True)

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

        setattr(course, field, value)

    db.commit()
    db.refresh(course)

    return course
#api for deleting a course by course_id
@router.delete("/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db)):

    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    enrollment = db.query(Enrollment).filter(
        Enrollment.course_id == course_id
    ).first()

    if enrollment:
        raise HTTPException(
            status_code=400,
            detail="Cannot delete course. Students are enrolled in this course."
        )

    db.delete(course)
    db.commit()

    return {"message": "Course deleted successfully"}
#api for get students of one course by course_id
@router.get(
    "/{course_id}/students",
    response_model=list[StudentEnrollmentResponse]
)
def get_course_students(
    course_id: int,
    db: Session = Depends(get_db)
):

    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    results = db.query(
        Student.id.label("student_id"),
        Student.name.label("student_name"),
        Enrollment.id.label("enrollment_id"),
        Enrollment.course_id.label("course_id")
    ).join(
        Enrollment, Student.id == Enrollment.student_id
    ).filter(
        Enrollment.course_id == course_id
    ).all()

    return [
        StudentEnrollmentResponse(**dict(row._mapping))
        for row in results
    ]