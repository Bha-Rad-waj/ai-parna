from pydantic import BaseModel, EmailStr
from typing import Optional


class StudentCreate(BaseModel):
    full_name: str
    mobile_number: str
    email: Optional[EmailStr] = None
    college: str
    degree: str
    branch: str
    semester: int
    preferred_language: str
    career_goal: str
    confidence_level: Optional[str] = None


class StudentResponse(BaseModel):
    id: int
    full_name: str
    mobile_number: str
    email: Optional[EmailStr] = None
    college: str
    degree: str
    branch: str
    semester: int
    preferred_language: str
    career_goal: str
    confidence_level: Optional[str] = None

    class Config:
        from_attributes = True