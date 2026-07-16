from fastapi import FastAPI
from database import Base, engine
from app.router.enrollment_router import router as router_enrollment
from app.router.student_router import router as router_student

from app.models.course_model import CourseModel
from app.models.student_model import StudentModel
from app.models.enrollment_model import EnrollmentModel

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(router_enrollment)
app.include_router(router_student)