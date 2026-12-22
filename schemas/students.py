from pydantic import BaseModel,ConfigDict
class StudentCreate(BaseModel):
    name:str
    email:str
    phone:str
    city:str
class StudentUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    phone: str | None = None
    city: str | None = None
class StudentResponse(BaseModel):
        id:int
        name:str
        email:str
        phone:str
        city:str
        model_config=ConfigDict(from_attributes=True)