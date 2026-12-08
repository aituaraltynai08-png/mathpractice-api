"""Puts the ready-made course (app/curriculum) into the database.

Safe to run many times: topics, lessons, test questions and problems that already exist are skipped,
so a teacher's own videos and changes stay. Run: python -m app.load_curriculum
"""
import random
import secrets
import zlib

from sqlalchemy import func, select

from app.auth import hash_password
from app.curriculum import GRADES
from app.database import SessionLocal
from app.models import Lesson, Problem, QuizQuestion, Topic, User

OWNER_EMAIL = "teacher@mail.kz"           # the demo teacher owns the course and can add videos to it
LEVELS = [("easy", 10), ("medium", 15), ("hard", 20)]


def course_owner(db):
    owner = db.scalar(select(User).where(User.email == OWNER_EMAIL))
    if owner is None:
        owner = User(name="Demo Teacher", email=OWNER_EMAIL, role="teacher",
                     password_hash=hash_password(secrets.token_urlsafe(16)))
        db.add(owner)
        db.flush()
    return owner


def mixed_options(item):
    """The right answer is written first in the course files; mix the options the same way every time."""
    options = [item["right"], *item["wrong"]]
    random.Random(zlib.crc32(item["question"].encode())).shuffle(options)
    return options, options.index(item["right"])


def add_lessons(topic, lessons):
    existing = {lesson.title.lower(): lesson for lesson in topic.lessons}
    for position, data in enumerate(lessons, start=1):
        lesson = existing.get(data["title"].lower())
        if lesson is None:
            lesson = Lesson(title=data["title"], position=position)
            topic.lessons.append(lesson)
        lesson.terms = lesson.terms or data["terms"]
        lesson.notes = lesson.notes or data["notes"]
        asked = {q.question for q in lesson.questions}
        for number, item in enumerate(data["quiz"], start=1):
            if item["question"] in asked:
                continue
            options, correct = mixed_options(item)
            lesson.questions.append(QuizQuestion(question=item["question"], options=options, correct=correct,
                                                 explanation=item["why"], position=number))


def add_problems(topic, problems):
    asked = {p.question.lower() for p in topic.problems}
    for (difficulty, points), item in zip(LEVELS, problems):
        question, answer, hint = item[:3]
        if question.lower() in asked:
            continue
        topic.problems.append(Problem(question=question, answer=answer, hint=hint, difficulty=difficulty,
                                      points=points, max_attempts=3, graph=item[3] if len(item) > 3 else None))


def load_curriculum(db):
    owner = course_owner(db)
    created = 0
    for grade, data in GRADES.items():
        for item in data["topics"]:
            topic = db.scalar(select(Topic).where(Topic.teacher_id == owner.id,
                                                  func.lower(Topic.title) == item["title"].lower()))
            if topic is None:
                topic = Topic(title=item["title"], grade=grade, teacher_id=owner.id)
                db.add(topic)
                created += 1
            topic.description = topic.description or item["description"]
            add_lessons(topic, item["lessons"])
            add_problems(topic, item["problems"])
            topic.is_published = True
            db.flush()
    db.commit()
    return created


def grade_info():
    """Short description of every grade for the grades page."""
    return [{"grade": grade, "about": data["about"]} for grade, data in GRADES.items()]


if __name__ == "__main__":
    session = SessionLocal()
    try:
        added = load_curriculum(session)
        print(f"Course is ready: {added} new topic(s) added.")
    finally:
        session.close()
