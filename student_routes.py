from __future__ import annotations

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

router = APIRouter(prefix="/students", tags=["students"])


class StudentCreate(BaseModel):
    roll_no: int = Field(..., ge=1, description="Unique student roll number")
    name: str = Field(..., min_length=1, max_length=100)
    course: str = Field(default="MCA", min_length=2, max_length=40)
    fees_paid: float = Field(default=0.0, ge=0.0)


class StudentRecord(StudentCreate):
    id: int


_STUDENTS: dict[int, StudentRecord] = {}
_NEXT_ID = 1


@router.post("", response_model=StudentRecord, status_code=201)
def create_student(payload: StudentCreate) -> StudentRecord:
    global _NEXT_ID
    if any(s.roll_no == payload.roll_no for s in _STUDENTS.values()):
        raise HTTPException(status_code=409, detail="Roll number already exists")
    record = StudentRecord(id=_NEXT_ID, **payload.model_dump())
    _STUDENTS[_NEXT_ID] = record
    _NEXT_ID += 1
    return record


@router.get("", response_model=list[StudentRecord])
def list_students(
    course: str | None = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
) -> list[StudentRecord]:
    items = list(_STUDENTS.values())
    if course:
        items = [s for s in items if s.course.lower() == course.lower()]
    return items[offset : offset + limit]


@router.get("/{student_id}", response_model=StudentRecord)
def get_student(student_id: int) -> StudentRecord:
    record = _STUDENTS.get(student_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return record
