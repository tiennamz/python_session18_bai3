from app.schema.student_schema import StudentResponse
from sqlalchemy.orm import Session, joinedload
from app.models.student_model import StudentModel
from app.models.enrollment_model import EnrollmentModel
from app.models.course_model import CourseModel


def show_student_service(id: int, db: Session):
    student_db = db.query(StudentModel).options(
        joinedload(StudentModel.enrollments).
        joinedload(EnrollmentModel.course)
    ).filter(StudentModel.id == id).first()
    
    if not student_db:
        return 'ID not found'
    
    list_course = []
    
    for enrollment in student_db.enrollments:
        list_course.append({
            "id": enrollment.course.id,
            "name": enrollment.course.name
        })
        
    
    return StudentResponse(
        student_id= student_db.id,
        full_name= student_db.full_name,
        courses=list_course
    )