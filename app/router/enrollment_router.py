from fastapi import APIRouter, status, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db
from app.services.enrollment_services import create_enrollment_service
from app.schema.enrollment_schema import CreateEnrollments




router = APIRouter(prefix='/enrollments', tags=['Enrollments'])

@router.post('/')
def create_enrollment(new_enrollment: CreateEnrollments, db: Session = Depends(get_db)):
    new = create_enrollment_service(new_enrollment, db)
    
    if new == 'Course not found':
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Course not found'
        )
    elif new == 'Student not found':
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Student not found'
        )
        
    if new == 'Student not ready':
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Student not ready'
        )
    elif new == 'Course not ready':
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Course not ready'
        )
        
        
    return new