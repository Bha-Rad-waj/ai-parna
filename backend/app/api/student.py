from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.student_profile import StudentProfile
from app.schemas.student import StudentCreate

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.get("/")
def get_students(db: Session = Depends(get_db)):
    students = db.query(StudentProfile).all()
    return students


@router.post("/register")
def register_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
        new_student = StudentProfile(
            full_name=student.full_name,
            mobile_number=student.mobile_number,
            email=student.email,
            college=student.college,
            degree=student.degree,
            branch=student.branch,
            semester=student.semester,
            preferred_language=student.preferred_language,
            career_goal=student.career_goal,
            confidence_level=student.confidence_level,
        )

        db.add(new_student)
        db.commit()
        db.refresh(new_student)

        return new_student