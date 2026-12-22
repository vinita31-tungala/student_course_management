from pydantic import BaseModel,ConfigDict
class CourseCreate(BaseModel):
    course_name:str
    fee:int
class CourseUpdate(BaseModel):
    course_name: str | None = None
    fee: int | None = None
class CourseResponse(BaseModel):
        id:int
        course_name:str
        fee:int
        model_config=ConfigDict(from_attributes=True)