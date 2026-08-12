from sqlalchemy import Column, Integer, String
from app.database.database import Base


class StudentProfile(Base):
    __tablename__ = "student_profiles"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String, nullable=False)
    mobile_number = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=True)

    college = Column(String, nullable=False)
    degree = Column(String, nullable=False)
    branch = Column(String, nullable=False)

    semester = Column(Integer, nullable=False)

    preferred_language = Column(String, nullable=False)

    career_goal = Column(String, nullable=False)

    confidence_level = Column(String, nullable=True)