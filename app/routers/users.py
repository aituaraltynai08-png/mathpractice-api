from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app import services
from app.auth import get_current_user
from app.database import get_db
from app.models import User
from app.schemas import (Achievement, ActivityDay, Mistake, Role, StudentProgress, TopicProgress, UserOut,
                         UserUpdate)

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("", response_model=list[UserOut])
def list_users(role: Optional[Role] = None, db: Session = Depends(get_db),
               current_user: User = Depends(get_current_user)):
    return services.list_users(db, role)


@router.get("/{user_id}", response_model=UserOut)
def get_user(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return services.get_user(db, user_id)


@router.patch("/{user_id}", response_model=UserOut)
def update_user(user_id: int, data: UserUpdate, db: Session = Depends(get_db),
                current_user: User = Depends(get_current_user)):
    return services.update_user(db, user_id, current_user, data)


@router.delete("/{user_id}", status_code=204)
def delete_user(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    services.delete_user(db, user_id, current_user)


@router.get("/{user_id}/progress", response_model=StudentProgress)
def get_progress(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return services.student_progress(db, user_id, current_user)


@router.get("/{user_id}/mistakes", response_model=list[Mistake])
def get_mistakes(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return services.student_mistakes(db, user_id, current_user)


@router.get("/{user_id}/achievements", response_model=list[Achievement])
def get_achievements(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return services.student_achievements(db, user_id, current_user)


@router.get("/{user_id}/activity", response_model=list[ActivityDay])
def get_activity(user_id: int, days: int = Query(14, ge=7, le=60), db: Session = Depends(get_db),
                 current_user: User = Depends(get_current_user)):
    return services.student_activity(db, user_id, current_user, days)


@router.get("/{user_id}/topic-progress", response_model=list[TopicProgress])
def topic_progress(user_id: int, grade: Optional[int] = Query(default=None, ge=5, le=11),
                   topic_id: Optional[int] = None, db: Session = Depends(get_db),
                   current_user: User = Depends(get_current_user)):
    """Progress in topics: of one grade, one topic, or (without filters) every started topic."""
    return services.student_topic_progress(db, user_id, current_user, grade, topic_id)
