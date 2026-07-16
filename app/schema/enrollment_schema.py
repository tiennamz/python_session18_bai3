from pydantic import BaseModel

class CreateEnrollments(BaseModel):
    student_id: int
    course_id: int
    


