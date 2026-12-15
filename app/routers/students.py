from fastapi import APIRouter, Depends
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import get_db
from app.exceptions import AppValidationError, DuplicateError, NotFoundError
from app.models.student import Student
from app.schemas.student import StudentCreate, StudentResponse

router = APIRouter(prefix="/students", tags=["students"])


def get_student_or_404(db: Session, student_id: int) -> Student:
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise NotFoundError(f"Student with id {student_id} not found")
    return student


@router.post("/", response_model=StudentResponse, status_code=201)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    # school rule Pydantic doesn't know about: only school emails allowed
    if not student.email.endswith(".edu"):
        raise AppValidationError("Email must be a school email ending in .edu")

    db_student = Student(**student.model_dump())
    try:
        db.add(db_student)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise DuplicateError(f"A student with email '{student.email}' already exists")
    db.refresh(db_student)
    return db_student


@router.get("/", response_model=list[StudentResponse])
def list_students(db: Session = Depends(get_db)):
    return db.query(Student).all()


@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    return get_student_or_404(db, student_id)


@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = get_student_or_404(db, student_id)
    db.delete(student)
    db.commit()
    return {"message": f"Student {student_id} deleted"}
