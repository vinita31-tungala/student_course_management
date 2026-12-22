from sqlalchemy import Column,String,Integer,ForeignKey,Date
from database import base
from sqlalchemy.orm import relationship

#Student Model
class Student(base):
    __tablename__='students'
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(40))
    email=Column(String(50),unique=True)
    phone=Column(String(12),unique=True)
    city=Column(String(50))

#Course Model  
class Course(base):
    __tablename__='courses'
    id=Column(Integer,primary_key=True,index=True)
    course_name=Column(String(30))
    fee=Column(Integer)

#Enrollment Model
class Enrollment(base):
    __tablename__='enrollments'
    id=Column(Integer,primary_key=True,index=True)
    student_id=Column(Integer,ForeignKey("students.id"))
    course_id=Column(Integer,ForeignKey("courses.id"))
    enrollment_date=Column(Date)
   


