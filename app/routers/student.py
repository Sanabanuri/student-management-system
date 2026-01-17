from fastapi import APIRouter,Depends, HTTPException
from sqlmodel import Session
from app.database.database import get_session
from app.models.student import Student
from app.schemas.student import StudentCreate, StudentRead, StudentUpdate

router = APIRouter(prefix="/students", tags=["students"])

@router.post("/", response_model=StudentRead)
def create_student(student: StudentCreate, db=Depends(get_session)):
    new_student = Student(**student.model_dump())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student


@router.get("/", response_model=list[StudentRead])
def read_students(db = Depends(get_session)):
    students = db.query(Student).all()
    return students

@router.get("/{student_id}", response_model=StudentRead)
def read_student(student_id: int, db = Depends(get_session)):
    student = db.query(Student).filter(Student.id == student_id).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.put("/{student_id}", response_model=StudentRead)
def update_student(student_id:int, student_data:StudentUpdate, db=Depends(get_session)):
    student = db.query(Student).filter(Student.id == student_id).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    
    updated_student = student_data.model_dump(exclude_unset=True)
    for key, value in updated_student.items():
        setattr(student, key, value)
    db.commit()
    db.refresh(student)
    return student
    

@router.delete("/{student_id}", response_model=StudentRead)
def delete_student(student_id: int, db = Depends(get_session)):
    student = db.query(Student).filter(Student.id == student_id).first()

    if student is None:
        raise HTTPException(status_code=404, detail="student not found")
    db.delete(student)
    db.commit()
    return student
    

