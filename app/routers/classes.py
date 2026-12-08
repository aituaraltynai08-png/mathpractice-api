from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app import services
from app.auth import get_current_user
from app.database import get_db
from app.models import User
from app.schemas import ClassCreate, ClassDetail, ClassOut, ClassPublic, JoinClass, StudentClassView

router = APIRouter(prefix="/classes", tags=["Classes"])


@router.post("", response_model=ClassOut, status_code=201)
def create_class(data: ClassCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return services.create_class(db, current_user.id, data)


@router.get("", response_model=list[ClassOut])
def list_classes(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return services.list_classes(db, current_user)


@router.post("/join", response_model=ClassOut)
def join_class(data: JoinClass, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return services.join_class(db, current_user.id, data)


@router.get("/search", response_model=list[ClassPublic])
def search_classes(q: str = Query(min_length=1, max_length=50), db: Session = Depends(get_db),
                   current_user: User = Depends(get_current_user)):
    return services.search_classes(db, q)


@router.post("/{class_id}/join", response_model=ClassOut)
def join_chosen_class(class_id: int, data: JoinClass, db: Session = Depends(get_db),
                      current_user: User = Depends(get_current_user)):
    return services.join_chosen_class(db, class_id, current_user.id, data)


@router.get("/{class_id}/my", response_model=StudentClassView)
def student_class_view(class_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return services.student_class_view(db, class_id, current_user)


@router.get("/{class_id}", response_model=ClassDetail)
def class_detail(class_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return services.class_detail(db, class_id, current_user.id)


@router.post("/{class_id}/code", response_model=ClassOut)
def new_code(class_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return services.new_code(db, class_id, current_user.id)


@router.delete("/{class_id}", status_code=204)
def delete_class(class_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    services.delete_class(db, class_id, current_user.id)


@router.delete("/{class_id}/members/{student_id}", status_code=204)
def remove_member(class_id: int, student_id: int, db: Session = Depends(get_db),
                  current_user: User = Depends(get_current_user)):
    services.remove_member(db, class_id, student_id, current_user)
