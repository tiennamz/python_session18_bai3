from fastapi import APIRouter, status, HTTPException, Depends
from app.services.student_service import show_student_service
from sqlalchemy.orm import Session
from database import get_db

router = APIRouter(prefix='/student', tags=['Students'])

@router.get('/{student_id}/courses')
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = show_student_service(student_id, db)
    
    if student == 'ID not found':
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='ID not found'
            
        )
        
    return student