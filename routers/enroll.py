from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Course, Student, Enrollment
from schemas.enrolls import EnrollmentCreate, EnrollmentUpdate, EnrollmentResponse

router = APIRouter()
#api for enrolling student in a course
@router.post("/", response_model=EnrollmentResponse, status_code=201)
def create_enrollment(
    enrollment: EnrollmentCreate,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == enrollment.student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    course = db.query(Course).filter(
        Course.id == enrollment.course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    new_enrollment = Enrollment(
        student_id=enrollment.student_id,
        course_id=enrollment.course_id,
        enrollment_date=enrollment.enrollment_date
    )

    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    return new_enrollment
#api for getting all the enrollments
@router.get("/", response_model=list[EnrollmentResponse])
def get_enrollments(db: Session = Depends(get_db)):

    enrollments = db.query(Enrollment).all()

    return enrollments
#api for get one enrollment by enroll_id
@router.get(
    "/{enrollment_id}",
    response_model=EnrollmentResponse
)
def get_enrollment(
    enrollment_id: int,
    db: Session = Depends(get_db)
):

    enrollment = db.query(Enrollment).filter(
        Enrollment.id == enrollment_id
    ).first()

    if not enrollment:
        raise HTTPException(
            status_code=404,
            detail="Enrollment not found"
        )

    return enrollment
#api for replace enrollment details by enrollment_id
@router.put(
    "/{enrollment_id}",
    response_model=EnrollmentResponse
)
def update_enrollment(
    enrollment_id: int,
    enrollment_data: EnrollmentCreate,
    db: Session = Depends(get_db)
):

    enrollment = db.query(Enrollment).filter(
        Enrollment.id == enrollment_id
    ).first()

    if not enrollment:
        raise HTTPException(
            status_code=404,
            detail="Enrollment not found"
        )

    student = db.query(Student).filter(
        Student.id == enrollment_data.student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    course = db.query(Course).filter(
        Course.id == enrollment_data.course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    enrollment.student_id = enrollment_data.student_id
    enrollment.course_id = enrollment_data.course_id
    enrollment.enrollment_date = enrollment_data.enrollment_date

    db.commit()
    db.refresh(enrollment)

    return enrollment
#api for update selected enrollment fields by enrollment_id
@router.patch(
    "/{enrollment_id}",
    response_model=EnrollmentResponse
)
def patch_enrollment(
    enrollment_id: int,
    enrollment_data: EnrollmentUpdate,
    db: Session = Depends(get_db)
):

    enrollment = db.query(Enrollment).filter(
        Enrollment.id == enrollment_id
    ).first()

    if not enrollment:
        raise HTTPException(
            status_code=404,
            detail="Enrollment not found"
        )

    update_data = enrollment_data.model_dump(exclude_unset=True)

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

        if field == "student_id":
            student = db.query(Student).filter(
                Student.id == value
            ).first()

            if not student:
                raise HTTPException(
                    status_code=404,
                    detail="Student not found"
                )

        if field == "course_id":
            course = db.query(Course).filter(
                Course.id == value
            ).first()

            if not course:
                raise HTTPException(
                    status_code=404,
                    detail="Course not found"
                )

        setattr(enrollment, field, value)

    db.commit()
    db.refresh(enrollment)

    return enrollment
#api for deleting enrollment by enrollment_id
@router.delete("/{enrollment_id}")
def delete_enrollment(
    enrollment_id: int,
    db: Session = Depends(get_db)
):

    enrollment = db.query(Enrollment).filter(
        Enrollment.id == enrollment_id
    ).first()

    if not enrollment:
        raise HTTPException(
            status_code=404,
            detail="Enrollment not found"
        )

    db.delete(enrollment)
    db.commit()

    return {"message": "Enrollment deleted successfully"}


