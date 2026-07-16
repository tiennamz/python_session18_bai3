from sqlalchemy import Column, Integer, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from database import Base
from sqlalchemy.sql import func



class EnrollmentModel(Base):
    __tablename__ = 'enrollments'
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    course_id = Column(Integer, ForeignKey("courses.id"))
    enrolled_at = Column(DateTime, server_default=func.now())
        
    student = relationship(
        "StudentModel", 
        back_populates="enrollments",
        uselist=False
    )
    
    course = relationship(
        "CourseModel", 
        back_populates="enrollments",
        uselist=False
    )