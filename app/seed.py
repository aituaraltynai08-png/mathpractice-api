# Demo data: users, the ready-made course (grades 5-11), class 7A with homework and some answers.
# Run once on an empty database: python -m app.seed
from datetime import datetime, timedelta, timezone

from sqlalchemy import select

from app.auth import hash_password
from app.database import SessionLocal
from app.load_curriculum import load_curriculum
from app.models import (Assignment, Attempt, ClassMember, Enrollment, QuizResult, SchoolClass, Topic, User)

DEMO_PASSWORD = "password123"
DEMO_CLASS_CODE = "MATH7A"


def seed():
    db = SessionLocal()
    if db.query(User).first():
        print("Database already has data, seed skipped.")
        db.close()
        return

    password = hash_password(DEMO_PASSWORD)  # every demo user has the same password
    teacher = User(name="Demo Teacher", email="teacher@mail.kz", role="teacher", password_hash=password)
    teacher2 = User(name="Second Teacher", email="teacher2@mail.kz", role="teacher", password_hash=password)
    s1 = User(name="Student One", email="student1@mail.kz", role="student", password_hash=password)
    s2 = User(name="Student Two", email="student2@mail.kz", role="student", password_hash=password)
    db.add_all([teacher, teacher2, s1, s2])
    db.flush()

    load_curriculum(db)          # 70 topics for grades 5-11, owned by the demo teacher

    def topic(title):
        return db.scalar(select(Topic).where(Topic.title == title))

    powers = topic("Powers")
    equations = topic("Linear equations")
    linear_function = topic("Linear function")

    # class 7A (grade 7) with both demo students
    class_7a = SchoolClass(name="7A", grade=7, code=DEMO_CLASS_CODE, teacher_id=teacher.id)
    db.add(class_7a)
    db.flush()
    db.add_all([ClassMember(class_id=class_7a.id, student_id=s1.id),
                ClassMember(class_id=class_7a.id, student_id=s2.id)])

    now = datetime.now(timezone.utc)
    db.add_all([
        Assignment(topic_id=equations.id, title="Equations: practice", due_at=now + timedelta(days=3),
                   problems=equations.problems[:2], class_id=class_7a.id),
        Assignment(topic_id=linear_function.id, title="Linear function: graphs", due_at=now + timedelta(days=9),
                   problems=linear_function.problems[:], class_id=class_7a.id),
        Assignment(topic_id=powers.id, title="Powers: warm-up", due_at=now - timedelta(days=1),
                   problems=powers.problems[:1], class_id=class_7a.id),
    ])

    # Student One has started "Linear equations": one lesson passed, one problem solved after a mistake
    first_lesson = equations.lessons[0]
    db.add_all([
        Enrollment(student_id=s1.id, topic_id=equations.id),
        Enrollment(student_id=s2.id, topic_id=equations.id),
        QuizResult(lesson_id=first_lesson.id, student_id=s1.id, best_score=3, total=3, tries=1),
        QuizResult(lesson_id=first_lesson.id, student_id=s2.id, best_score=2, total=3, tries=2),
        Attempt(problem_id=equations.problems[0].id, student_id=s1.id, answer="15", is_correct=False,
                attempt_number=1, points=0),
        Attempt(problem_id=equations.problems[0].id, student_id=s1.id, answer="5", is_correct=True,
                attempt_number=2, points=8),
        Attempt(problem_id=equations.problems[0].id, student_id=s2.id, answer="5", is_correct=True,
                attempt_number=1, points=10),
    ])
    db.commit()
    db.close()
    print(f"Demo data added. All demo users have the password: {DEMO_PASSWORD}")
    print(f"Demo class 7A invite code: {DEMO_CLASS_CODE}")


if __name__ == "__main__":
    seed()
