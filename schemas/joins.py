from pydantic import BaseModel

# Student and Course JOIN Response
class StudentCourseResponse(BaseModel):
    student_id: int | None
    student_name: str | None
    course_id: int | None
    course_name: str | None


# Student and Enrollment JOIN Response
class StudentEnrollmentResponse(BaseModel):
    student_id: int | None
    student_name: str | None
    enrollment_id: int | None
    course_id: int | None