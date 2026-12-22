from pydantic import BaseModel,ConfigDict
from datetime import date
class EnrollmentCreate(BaseModel):
    student_id:int
    course_id:int
    enrollment_date:date
class EnrollmentUpdate(BaseModel):
    student_id: int | None = None
    course_id: int | None = None
    enrollment_date: date | None = None
class EnrollmentResponse(BaseModel):
        id:int
        student_id:int
        course_id:int
        enrollment_date:date
        model_config=ConfigDict(from_attributes=True)