from typing import Optional

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import services
from app.auth import get_current_user, get_optional_user
from app.database import get_db
from app.models import User
from app.schemas import (LessonCreate, LessonOut, LessonUpdate, QuestionCreate, QuestionOut, QuizAnswers,
                         QuizCheck)

router = APIRouter(tags=["Lessons and tests"])


@router.get("/topics/{topic_id}/lessons", response_model=list[LessonOut])
def list_lessons(topic_id: int, db: Session = Depends(get_db)):
    return services.list_lessons(db, topic_id)


@router.post("/topics/{topic_id}/lessons", response_model=LessonOut, status_code=201)
def add_lesson(topic_id: int, data: LessonCreate, db: Session = Depends(get_db),
               current_user: User = Depends(get_current_user)):
    return services.add_lesson(db, topic_id, current_user.id, data)


@router.patch("/lessons/{lesson_id}", response_model=LessonOut)
def update_lesson(lesson_id: int, data: LessonUpdate, db: Session = Depends(get_db),
                  current_user: User = Depends(get_current_user)):
    return services.update_lesson(db, lesson_id, current_user.id, data)


@router.delete("/lessons/{lesson_id}", status_code=204)
def delete_lesson(lesson_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    services.delete_lesson(db, lesson_id, current_user.id)


@router.post("/lessons/{lesson_id}/questions", response_model=QuestionOut, status_code=201)
def add_question(lesson_id: int, data: QuestionCreate, db: Session = Depends(get_db),
                 current_user: User = Depends(get_current_user)):
    return services.add_question(db, lesson_id, current_user.id, data)


@router.delete("/questions/{question_id}", status_code=204)
def delete_question(question_id: int, db: Session = Depends(get_db),
                    current_user: User = Depends(get_current_user)):
    services.delete_question(db, question_id, current_user.id)


@router.post("/lessons/{lesson_id}/quiz", response_model=QuizCheck)
def check_quiz(lesson_id: int, data: QuizAnswers, db: Session = Depends(get_db),
               current_user: Optional[User] = Depends(get_optional_user)):
    """Guests can try the test too; only a student's result is saved."""
    return services.check_quiz(db, lesson_id, current_user, data)
