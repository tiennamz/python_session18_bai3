from pydantic import BaseModel, ConfigDict

class CourseInStudent(BaseModel):
    id: int
    name: str
    
    model_config = ConfigDict(from_attributes=True)



class StudentResponse(BaseModel):
    student_id: int
    full_name:str
    courses: list[CourseInStudent]
    