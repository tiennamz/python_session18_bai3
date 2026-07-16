from sqlalchemy.orm import Session
from app.schema.enrollment_schema import CreateEnrollments
from app.models.course_model import CourseModel, StatusCourse
from app.models.student_model import StudentModel, StatusStudent
from app.models.enrollment_model import EnrollmentModel



def create_enrollment_service(new_enrollment: CreateEnrollments, db: Session):
    is_existed_student = db.query(StudentModel).filter(StudentModel.id == new_enrollment.student_id).first()
    is_existed_course = db.query(CourseModel).filter(CourseModel.id == new_enrollment.course_id).first()
    
    if not is_existed_course:
        return 'Course not found'
    
    elif not is_existed_student:
        return 'Student not found'
        
    status_stu = db.query(StudentModel.status).filter(StudentModel.id == new_enrollment.student_id).scalar() == StatusStudent.ACTIVE
    status_course = db.query(CourseModel.status).filter(CourseModel.id == new_enrollment.course_id).scalar() == StatusCourse.OPEN
    
    if not status_stu:
        return 'Student not ready'
    
    elif not status_course:
        return 'Course not ready'
        
    new = EnrollmentModel(**new_enrollment.model_dump())
    
    db.add(new)
    db.commit()
    db.refresh(new)
    
    return new