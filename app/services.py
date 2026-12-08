# Business logic. Routers only call these functions; all rules live here.
import re
import secrets
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from fractions import Fraction
from urllib.parse import parse_qs, urlparse

from fastapi import HTTPException
from sqlalchemy import delete, desc, func, select
from sqlalchemy.orm import Session

from app.auth import create_access_token, hash_password, verify_password
from app.models import (Assignment, Attempt, ClassMember, Enrollment, Lesson, Problem, QuizQuestion,
                        QuizResult, SchoolClass, Topic, User)

POINTS_BY_TRY = {1: 1.0, 2: 0.75, 3: 0.5}
LATE_PENALTY = 0.5  
LEVELS = ["easy", "medium", "hard"]


def now():
    return datetime.now(timezone.utc)

def as_utc(moment: datetime) -> datetime:
    return moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc)

def get_user(db: Session, user_id: int):
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail=f"User {user_id} not found")
    return user

def check_role(db: Session, user_id: int, role: str):
    user = get_user(db, user_id)
    if user.role != role:
        raise HTTPException(status_code=403, detail=f"Only a {role} can do this")
    return user

def ensure_email_free(db: Session, email: str, exclude_id=None):
    stmt = select(User).where(User.email == email)
    if exclude_id is not None:
        stmt = stmt.where(User.id != exclude_id)
    if db.scalar(stmt):
        raise HTTPException(status_code=409, detail="Email is already registered")

def check_self(current_user, user_id: int):
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="You can change only your own account")


def check_self_or_teacher(current_user, user_id: int):
    # students see only their own data; teachers can see any student
    if current_user.role == "student" and current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Students can see only their own data")

def register_user(db: Session, data):
    email = data.email.lower()
    ensure_email_free(db, email)
    user = User(name=data.name, email=email, role=data.role.value,
                password_hash=hash_password(data.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def login(db: Session, data):
    user = db.scalar(select(User).where(User.email == data.email.lower()))
    if user is None or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid email or password",
                            headers={"WWW-Authenticate": "Bearer"})
    return {"access_token": create_access_token(user.id), "token_type": "bearer"}


def list_users(db: Session, role):
    stmt = select(User).order_by(User.id)
    if role is not None:
        stmt = stmt.where(User.role == role.value)
    return db.scalars(stmt).all()


def update_user(db: Session, user_id: int, current_user, data):
    user = get_user(db, user_id)
    check_self(current_user, user_id)
    changes = data.model_dump(exclude_unset=True)
    if not changes:
        raise HTTPException(status_code=400, detail="Nothing to update")
    if "email" in changes:
        changes["email"] = changes["email"].lower()
        ensure_email_free(db, changes["email"], exclude_id=user.id)
    for field, value in changes.items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
    return user

def delete_user(db: Session, user_id: int, current_user):
    user = get_user(db, user_id)
    check_self(current_user, user_id)
    if user.topics:
        raise HTTPException(status_code=409, detail=f"Teacher still has {len(user.topics)} topic(s). Delete them first")
    db.delete(user)  # a student's attempts and enrollments are deleted with them (cascade)
    db.commit()

def get_topic(db: Session, topic_id: int):
    topic = db.get(Topic, topic_id)
    if topic is None:
        raise HTTPException(status_code=404, detail=f"Topic {topic_id} not found")
    return topic

def get_own_topic(db: Session, topic_id: int, teacher_id: int):
    topic = get_topic(db, topic_id)
    check_role(db, teacher_id, "teacher")
    if topic.teacher_id != teacher_id:
        raise HTTPException(status_code=403, detail="Only the author of the topic can change it")
    return topic

def ensure_title_free(db: Session, teacher_id: int, title: str, exclude_id=None):
    stmt = select(Topic).where(Topic.teacher_id == teacher_id, func.lower(Topic.title) == title.lower())
    if exclude_id is not None:
        stmt = stmt.where(Topic.id != exclude_id)
    if db.scalar(stmt):
        raise HTTPException(status_code=409, detail="You already have a topic with this title")

def create_topic(db: Session, teacher_id: int, data):
    check_role(db, teacher_id, "teacher")
    ensure_title_free(db, teacher_id, data.title)
    topic = Topic(teacher_id=teacher_id, **data.model_dump())
    db.add(topic)
    db.commit()
    db.refresh(topic)
    return topic

def list_grades(db: Session):
    """Grades 5-11 with a short description and the number of published topics."""
    from app.curriculum import GRADES
    counts = dict(db.execute(select(Topic.grade, func.count(Topic.id)).where(Topic.is_published)
                             .group_by(Topic.grade)).all())
    return [{"grade": grade, "about": GRADES.get(grade, {}).get("about", ""), "topic_count": counts.get(grade, 0)}
            for grade in range(5, 12)]


def list_topics(db: Session, grade, search, published):
    stmt = select(Topic).order_by(Topic.id)
    if grade is not None:
        stmt = stmt.where(Topic.grade == grade)
    if search:
        stmt = stmt.where(Topic.title.ilike(f"%{search}%"))
    if published is not None:
        stmt = stmt.where(Topic.is_published == published)
    return db.scalars(stmt).all()

def update_topic(db: Session, topic_id: int, teacher_id: int, data):
    topic = get_own_topic(db, topic_id, teacher_id)
    changes = data.model_dump(exclude_unset=True)
    if not changes:
        raise HTTPException(status_code=400, detail="Nothing to update")
    if "title" in changes:
        ensure_title_free(db, teacher_id, changes["title"], exclude_id=topic.id)
    for field, value in changes.items():
        setattr(topic, field, value)
    db.commit()
    db.refresh(topic)
    return topic

def delete_topic(db: Session, topic_id: int, teacher_id: int):
    topic = get_own_topic(db, topic_id, teacher_id)
    if topic.problems:
        raise HTTPException(status_code=409, detail="Topic has problems. Delete them first")
    db.delete(topic)
    db.commit()

def publish_topic(db: Session, topic_id: int, teacher_id: int):
    topic = get_own_topic(db, topic_id, teacher_id)
    if topic.is_published:
        raise HTTPException(status_code=409, detail="Topic is already published")
    if not topic.problems:
        raise HTTPException(status_code=400, detail="Add at least one problem before publishing")
    topic.is_published = True
    db.commit()
    db.refresh(topic)
    return topic

def find_enrollment(db: Session, student_id: int, topic_id: int):
    return db.scalar(select(Enrollment).where(Enrollment.student_id == student_id,
                                              Enrollment.topic_id == topic_id))

def enroll(db: Session, topic_id: int, student_id: int):
    topic = get_topic(db, topic_id)
    check_role(db, student_id, "student")
    if not topic.is_published:
        raise HTTPException(status_code=400, detail="Topic is not published yet")
    if find_enrollment(db, student_id, topic_id):
        raise HTTPException(status_code=409, detail="Student is already enrolled in this topic")
    enrollment = Enrollment(student_id=student_id, topic_id=topic_id)
    db.add(enrollment)
    db.commit()
    db.refresh(enrollment)
    return enrollment


def list_topic_students(db: Session, topic_id: int, teacher_id: int):
    topic = get_own_topic(db, topic_id, teacher_id)
    return [e.student for e in topic.enrollments]

def create_problem(db: Session, topic_id: int, teacher_id: int, data):
    topic = get_own_topic(db, topic_id, teacher_id)
    if any(p.question.lower() == data.question.lower() for p in topic.problems):
        raise HTTPException(status_code=409, detail="This topic already has the same problem")
    problem = Problem(topic_id=topic.id, **data.model_dump(mode="json"))
    db.add(problem)
    db.commit()
    db.refresh(problem)
    return problem


def list_problems(db: Session, topic_id: int, difficulty):
    get_topic(db, topic_id)
    stmt = select(Problem).where(Problem.topic_id == topic_id).order_by(Problem.id)
    if difficulty is not None:
        stmt = stmt.where(Problem.difficulty == difficulty.value)
    return db.scalars(stmt).all()


def get_problem(db: Session, problem_id: int):
    problem = db.get(Problem, problem_id)
    if problem is None:
        raise HTTPException(status_code=404, detail=f"Problem {problem_id} not found")
    return problem


def get_own_problem(db: Session, problem_id: int, teacher_id: int):
    problem = get_problem(db, problem_id)
    get_own_topic(db, problem.topic_id, teacher_id)
    return problem


def update_problem(db: Session, problem_id: int, teacher_id: int, data):
    problem = get_own_problem(db, problem_id, teacher_id)
    changes = data.model_dump(exclude_unset=True, mode="json")
    if not changes:
        raise HTTPException(status_code=400, detail="Nothing to update")
    if "answer" in changes and problem.attempts:
        raise HTTPException(status_code=409, detail="Students already answered, the answer can't be changed")
    for field, value in changes.items():
        setattr(problem, field, value)
    db.commit()
    db.refresh(problem)
    return problem


def delete_problem(db: Session, problem_id: int, teacher_id: int):
    problem = get_own_problem(db, problem_id, teacher_id)
    if problem.attempts:
        raise HTTPException(status_code=409, detail="Students already answered, the problem can't be deleted")
    db.delete(problem)
    db.commit()

def clean_answer(text: str) -> str:
    # "−3" (typographic minus) -> "-3", "2,5" -> "2.5", spaces removed
    return text.strip().lower().replace("−", "-").replace(",", ".").replace(" ", "")


def answers_match(given: str, correct: str) -> bool:
    # numbers and fractions: "5" == "5.0", "3/4" == "0.75"; text: ignore case and spaces
    given, correct = clean_answer(given), clean_answer(correct)
    try:
        return Fraction(given) == Fraction(correct)
    except (ValueError, ZeroDivisionError):
        return given == correct


def submit_attempt(db: Session, problem_id: int, student_id: int, data):
    problem = get_problem(db, problem_id)
    check_role(db, student_id, "student")
    if not find_enrollment(db, student_id, problem.topic_id):
        raise HTTPException(status_code=403, detail="Enroll in the topic first")
    check_level_unlocked(db, student_id, problem)

    previous = db.scalars(select(Attempt).where(Attempt.problem_id == problem_id,
                                                Attempt.student_id == student_id)).all()
    if any(a.is_correct for a in previous):
        raise HTTPException(status_code=409, detail="You already solved this problem")
    if len(previous) >= problem.max_attempts:
        raise HTTPException(status_code=409, detail="No attempts left")

    number = len(previous) + 1
    is_correct = answers_match(data.answer, problem.answer)
    late = problem.assignment is not None and now() > as_utc(problem.assignment.due_at)
    share = POINTS_BY_TRY.get(number, 0.25) * (LATE_PENALTY if late else 1)
    points = round(problem.points * share) if is_correct else 0

    attempt = Attempt(problem_id=problem_id, student_id=student_id, answer=data.answer,
                      is_correct=is_correct, attempt_number=number, points=points)
    db.add(attempt)
    db.commit()
    db.refresh(attempt)

    left = 0 if is_correct else problem.max_attempts - number
    if is_correct:
        message = f"Correct! +{points} points" + (" (late: half points)" if late else "")
    elif left > 0:
        message = f"Wrong answer. Attempts left: {left}"
    else:
        message = "Wrong answer. No attempts left"

    return {
        "id": attempt.id, "problem_id": problem_id, "student_id": student_id,
        "answer": attempt.answer, "is_correct": is_correct, "attempt_number": number,
        "points": points, "created_at": attempt.created_at,
        "late": late, "message": message, "attempts_left": left,
        "hint": problem.hint if not is_correct and left > 0 else None,
        "correct_answer": problem.answer if not is_correct and left == 0 else None,
    }


def list_attempts(db: Session, current_user, student_id, problem_id, is_correct):
    stmt = select(Attempt).order_by(Attempt.id.desc())
    if current_user.role == "student":
        # a student sees only their own attempts
        stmt = stmt.where(Attempt.student_id == current_user.id)
    else:
        # a teacher sees attempts only in their own topics
        stmt = stmt.join(Attempt.problem).join(Problem.topic).where(Topic.teacher_id == current_user.id)
        if student_id is not None:
            stmt = stmt.where(Attempt.student_id == student_id)
    if problem_id is not None:
        stmt = stmt.where(Attempt.problem_id == problem_id)
    if is_correct is not None:
        stmt = stmt.where(Attempt.is_correct == is_correct)
    return db.scalars(stmt).all()


def reset_attempts(db: Session, problem_id: int, teacher_id: int, student_id):
    problem = get_own_problem(db, problem_id, teacher_id)
    stmt = delete(Attempt).where(Attempt.problem_id == problem.id)
    if student_id is not None:
        get_user(db, student_id)
        stmt = stmt.where(Attempt.student_id == student_id)
    deleted = db.execute(stmt).rowcount
    db.commit()
    return {"problem_id": problem.id, "deleted_attempts": deleted}


# ================= progress and statistics =================
def student_progress(db: Session, student_id: int, current_user):
    student = get_user(db, student_id)
    check_self_or_teacher(current_user, student_id)
    if student.role != "student":
        raise HTTPException(status_code=400, detail="This user is not a student")

    topics = []
    for enrollment in student.enrollments:
        topic = enrollment.topic
        problem_ids = {p.id for p in topic.problems}
        attempts = [a for a in student.attempts if a.problem_id in problem_ids]
        topics.append({
            "topic_id": topic.id,
            "title": topic.title,
            "solved": sum(1 for a in attempts if a.is_correct),
            "total_problems": len(problem_ids),
            "score": sum(a.points for a in attempts),
            "max_score": sum(p.points for p in topic.problems),
        })
    return {"student_id": student.id, "name": student.name,
            "total_score": sum(t["score"] for t in topics), "topics": topics}


def leaderboard(db: Session, topic_id: int, limit: int):
    get_topic(db, topic_id)
    score = func.sum(Attempt.points).label("score")
    solved = func.count(Attempt.id).filter(Attempt.is_correct).label("solved")
    stmt = (
        select(User.id, User.name, score, solved)
        .join(Attempt, Attempt.student_id == User.id)
        .join(Problem, Problem.id == Attempt.problem_id)
        .where(Problem.topic_id == topic_id)
        .group_by(User.id, User.name)
        .order_by(desc("score"), desc("solved"), User.name)
        .limit(limit)
    )
    rows = db.execute(stmt).all()
    return [{"rank": i, "student_id": r.id, "name": r.name, "score": r.score, "solved": r.solved}
            for i, r in enumerate(rows, start=1)]


def topic_stats(db: Session, topic_id: int, teacher_id: int):
    topic = get_own_topic(db, topic_id, teacher_id)
    problems = []
    for p in topic.problems:
        tried = {a.student_id for a in p.attempts}
        solved = {a.student_id for a in p.attempts if a.is_correct}
        problems.append({
            "problem_id": p.id,
            "question": p.question,
            "total_attempts": len(p.attempts),
            "students_tried": len(tried),
            "students_solved": len(solved),
            "success_rate": round(100 * len(solved) / len(tried), 1) if tried else 0.0,
        })
    return {"topic_id": topic.id, "title": topic.title,
            "enrolled_students": len(topic.enrollments), "problems": problems}


# ================= levels: easy -> medium -> hard =================
def solved_problem_ids(db: Session, student_id: int) -> set[int]:
    stmt = select(Attempt.problem_id).where(Attempt.student_id == student_id, Attempt.is_correct)
    return set(db.scalars(stmt).all())


def unlocked_levels(topic, solved_ids: set[int]) -> set[str]:
    """Easy is always open. The next level opens when every problem of the previous level is solved."""
    unlocked = {"easy"}
    for previous, next_level in zip(LEVELS, LEVELS[1:]):
        previous_problems = [p for p in topic.problems if p.difficulty == previous]
        if all(p.id in solved_ids for p in previous_problems):
            unlocked.add(next_level)
        else:
            break
    return unlocked


def check_level_unlocked(db: Session, student_id: int, problem):
    levels = unlocked_levels(problem.topic, solved_problem_ids(db, student_id))
    if problem.difficulty not in levels:
        previous = LEVELS[LEVELS.index(problem.difficulty) - 1]
        raise HTTPException(status_code=403,
                            detail=f"Level '{problem.difficulty}' is locked. Solve all {previous} problems first")


def student_problems(db: Session, topic_id: int, student_id: int):
    """Problems of a topic with the status for one student: locked, available, solved, failed."""
    topic = get_topic(db, topic_id)
    check_role(db, student_id, "student")
    if not find_enrollment(db, student_id, topic_id):
        raise HTTPException(status_code=403, detail="Enroll in the topic first")

    solved_ids = solved_problem_ids(db, student_id)
    levels = unlocked_levels(topic, solved_ids)
    result = []
    for p in sorted(topic.problems, key=lambda p: (LEVELS.index(p.difficulty), p.id)):
        used = sum(1 for a in p.attempts if a.student_id == student_id)
        if p.id in solved_ids:
            status = "solved"
        elif p.difficulty not in levels:
            status = "locked"
        elif used >= p.max_attempts:
            status = "failed"
        else:
            status = "available"
        result.append({"id": p.id, "question": p.question, "difficulty": p.difficulty, "points": p.points,
                       "status": status, "attempts_used": used, "max_attempts": p.max_attempts,
                       "assignment_id": p.assignment_id, "graph": p.graph})
    return result


# ================= assignments (homework with a deadline) =================
def get_assignment(db: Session, assignment_id: int):
    assignment = db.get(Assignment, assignment_id)
    if assignment is None:
        raise HTTPException(status_code=404, detail=f"Assignment {assignment_id} not found")
    return assignment


def get_own_assignment(db: Session, assignment_id: int, teacher_id: int):
    assignment = get_assignment(db, assignment_id)
    get_own_topic(db, assignment.topic_id, teacher_id)
    return assignment


def check_deadline_in_future(due_at: datetime):
    if as_utc(due_at) <= now():
        raise HTTPException(status_code=400, detail="Deadline must be in the future")


def create_assignment(db: Session, topic_id: int, teacher_id: int, data):
    topic = get_own_topic(db, topic_id, teacher_id)
    if not topic.is_published:
        raise HTTPException(status_code=400, detail="Publish the topic before giving homework")
    check_deadline_in_future(data.due_at)
    if len(set(data.problem_ids)) != len(data.problem_ids):
        raise HTTPException(status_code=400, detail="Problem ids must not repeat")

    problems = []
    for problem_id in data.problem_ids:
        problem = get_problem(db, problem_id)
        if problem.topic_id != topic.id:
            raise HTTPException(status_code=400, detail=f"Problem {problem_id} is not from this topic")
        if problem.assignment_id is not None:
            raise HTTPException(status_code=409,
                                detail=f"Problem {problem_id} is already in assignment {problem.assignment_id}")
        problems.append(problem)

    if data.class_id is not None:
        get_own_class(db, data.class_id, teacher_id)       # 404 / 403
    assignment = Assignment(topic_id=topic.id, title=data.title, due_at=data.due_at, problems=problems,
                            class_id=data.class_id)
    db.add(assignment)
    db.commit()
    db.refresh(assignment)
    return assignment


def list_assignments(db: Session, topic_id: int):
    get_topic(db, topic_id)
    stmt = select(Assignment).where(Assignment.topic_id == topic_id).order_by(Assignment.due_at)
    return db.scalars(stmt).all()


def update_assignment(db: Session, assignment_id: int, teacher_id: int, data):
    assignment = get_own_assignment(db, assignment_id, teacher_id)
    changes = data.model_dump(exclude_unset=True)
    if not changes:
        raise HTTPException(status_code=400, detail="Nothing to update")
    if "due_at" in changes:
        check_deadline_in_future(changes["due_at"])
    for field, value in changes.items():
        setattr(assignment, field, value)
    db.commit()
    db.refresh(assignment)
    return assignment


def delete_assignment(db: Session, assignment_id: int, teacher_id: int):
    assignment = get_own_assignment(db, assignment_id, teacher_id)
    db.delete(assignment)  # its problems stay in the topic, just without an assignment
    db.commit()


def assignment_status(assignment, student_id: int, solved_ids: set[int]):
    total = len(assignment.problems)
    solved = sum(1 for p in assignment.problems if p.id in solved_ids)
    started = any(a.student_id == student_id for p in assignment.problems for a in p.attempts)
    if total and solved == total:
        status = "completed"
    elif now() > as_utc(assignment.due_at):
        status = "overdue"
    elif started:
        status = "in_progress"
    else:
        status = "not_started"
    return status, solved, total


def student_assignments(db: Session, student_id: int, current_user):
    student = get_user(db, student_id)
    check_self_or_teacher(current_user, student_id)
    if student.role != "student":
        raise HTTPException(status_code=400, detail="This user is not a student")
    solved_ids = solved_problem_ids(db, student_id)
    result = []
    for assignment in visible_assignments(student):
        status, solved, total = assignment_status(assignment, student_id, solved_ids)
        result.append({"assignment_id": assignment.id, "title": assignment.title,
                       "topic_id": assignment.topic_id, "topic_title": assignment.topic.title,
                       "class_id": assignment.class_id, "class_name": assignment.class_name, "due_at": assignment.due_at,
                       "status": status, "solved": solved, "total": total})
    return sorted(result, key=lambda a: a["due_at"])


def visible_assignments(student) -> list:
    """Homework a student gets: for the whole topic (if enrolled) or for one of their classes."""
    found = {}
    for enrollment in student.enrollments:
        for assignment in enrollment.topic.assignments:
            if assignment.class_id is None:
                found[assignment.id] = assignment
    for membership in student.memberships:
        for assignment in membership.school_class.assignments:
            found[assignment.id] = assignment
    return list(found.values())


def assignment_report(db: Session, assignment_id: int, teacher_id: int):
    assignment = get_own_assignment(db, assignment_id, teacher_id)
    if assignment.school_class:
        students = [m.student for m in assignment.school_class.members]
    else:
        students = [e.student for e in assignment.topic.enrollments]
    rows = []
    for student in students:
        status, solved, total = assignment_status(assignment, student.id, solved_problem_ids(db, student.id))
        rows.append({"student_id": student.id, "name": student.name,
                     "status": status, "solved": solved, "total": total})
    return {"assignment_id": assignment.id, "title": assignment.title,
            "due_at": assignment.due_at, "students": rows}


# ================= theory and video lessons =================
YOUTUBE_ID = re.compile(r"^[A-Za-z0-9_-]{11}$")


def youtube_id(url: str) -> str:
    """Takes any normal YouTube link and returns the 11-character video id."""
    url = url.strip()
    if YOUTUBE_ID.match(url):
        return url
    parsed = urlparse(url if "://" in url else "https://" + url)
    host = parsed.netloc.lower().removeprefix("www.").removeprefix("m.")
    candidate = ""
    if host == "youtu.be":
        candidate = parsed.path.strip("/").split("/")[0]
    elif host in ("youtube.com", "youtube-nocookie.com", "music.youtube.com"):
        if parsed.path == "/watch":
            candidate = parse_qs(parsed.query).get("v", [""])[0]
        else:
            parts = parsed.path.strip("/").split("/")
            if len(parts) >= 2 and parts[0] in ("embed", "shorts", "live", "v"):
                candidate = parts[1]
    if not YOUTUBE_ID.match(candidate):
        raise HTTPException(status_code=400,
                            detail="Paste a YouTube video link, e.g. https://www.youtube.com/watch?v=...")
    return candidate


def get_lesson(db: Session, lesson_id: int):
    lesson = db.get(Lesson, lesson_id)
    if lesson is None:
        raise HTTPException(status_code=404, detail=f"Lesson {lesson_id} not found")
    return lesson


def get_own_lesson(db: Session, lesson_id: int, teacher_id: int):
    lesson = get_lesson(db, lesson_id)
    get_own_topic(db, lesson.topic_id, teacher_id)
    return lesson


def list_lessons(db: Session, topic_id: int):
    return get_topic(db, topic_id).lessons


def video_from_url(topic, url, lesson_id=None):
    """Empty link = no video. Otherwise the id, and the same video can't be in a topic twice."""
    if not url or not url.strip():
        return None
    video_id = youtube_id(url)
    if any(l.video_id == video_id and l.id != lesson_id for l in topic.lessons):
        raise HTTPException(status_code=409, detail="This video is already in the topic")
    return video_id


def add_lesson(db: Session, topic_id: int, teacher_id: int, data):
    topic = get_own_topic(db, topic_id, teacher_id)
    position = max((lesson.position for lesson in topic.lessons), default=0) + 1
    lesson = Lesson(topic_id=topic.id, title=data.title, video_id=video_from_url(topic, data.url),
                    terms=data.terms, notes=data.notes, position=position)
    db.add(lesson)
    db.commit()
    db.refresh(lesson)
    return lesson


def update_lesson(db: Session, lesson_id: int, teacher_id: int, data):
    lesson = get_own_lesson(db, lesson_id, teacher_id)
    changes = data.model_dump(exclude_unset=True)
    if not changes:
        raise HTTPException(status_code=400, detail="Nothing to update")
    if "url" in changes:
        lesson.video_id = video_from_url(lesson.topic, changes.pop("url"), lesson.id)
    for field, value in changes.items():
        setattr(lesson, field, value)
    db.commit()
    db.refresh(lesson)
    return lesson


def delete_lesson(db: Session, lesson_id: int, teacher_id: int):
    lesson = get_own_lesson(db, lesson_id, teacher_id)
    db.delete(lesson)       # its questions and results go with it (cascade)
    db.commit()


# ================= mini tests =================
PASS_SHARE = 0.6            # 2 of 3 right answers = the lesson is passed


def is_passed(score: int, total: int) -> bool:
    return total == 0 or score >= total * PASS_SHARE


def add_question(db: Session, lesson_id: int, teacher_id: int, data):
    lesson = get_own_lesson(db, lesson_id, teacher_id)
    options = [data.correct.strip()] + [w.strip() for w in data.wrong]
    if len({o.lower() for o in options}) != len(options):
        raise HTTPException(status_code=400, detail="Answer options must be different")
    secrets.SystemRandom().shuffle(options)            # the right answer is not always first
    position = max((q.position for q in lesson.questions), default=0) + 1
    question = QuizQuestion(lesson_id=lesson.id, question=data.question, options=options,
                            correct=options.index(data.correct.strip()), explanation=data.explanation,
                            position=position)
    db.add(question)
    db.commit()
    db.refresh(question)
    return question


def delete_question(db: Session, question_id: int, teacher_id: int):
    question = db.get(QuizQuestion, question_id)
    if question is None:
        raise HTTPException(status_code=404, detail=f"Question {question_id} not found")
    get_own_lesson(db, question.lesson_id, teacher_id)
    db.delete(question)
    db.commit()


def check_quiz(db: Session, lesson_id: int, user, data):
    """Checks the answers. For a student the best result is saved and the topic is started automatically."""
    lesson = get_lesson(db, lesson_id)
    questions = lesson.questions
    if len(data.answers) != len(questions):
        raise HTTPException(status_code=400, detail=f"Send {len(questions)} answers, one for every question")

    results = []
    for question, chosen in zip(questions, data.answers):
        results.append({"question_id": question.id, "chosen": chosen, "correct": question.correct,
                        "is_correct": chosen == question.correct, "explanation": question.explanation})
    score = sum(r["is_correct"] for r in results)
    answer = {"score": score, "total": len(questions), "passed": is_passed(score, len(questions)),
              "saved": False, "best_score": None, "results": results}

    if user is None or user.role != "student":
        return answer
    result = db.scalar(select(QuizResult).where(QuizResult.lesson_id == lesson.id,
                                                QuizResult.student_id == user.id))
    if result is None:
        result = QuizResult(lesson_id=lesson.id, student_id=user.id, best_score=score, total=len(questions), tries=1)
        db.add(result)
    else:
        result.best_score = max(result.best_score, score)
        result.total = len(questions)
        result.tries += 1
    if lesson.topic.is_published and not find_enrollment(db, user.id, lesson.topic_id):
        db.add(Enrollment(student_id=user.id, topic_id=lesson.topic_id))
    db.commit()
    answer.update(saved=True, best_score=result.best_score)
    return answer


def topic_progress(topic, student) -> dict:
    """How much of a topic one student finished: passed lessons + solved problems."""
    passed = [r.lesson_id for r in student.quiz_results
              if r.lesson.topic_id == topic.id and is_passed(r.best_score, r.total)]
    solved = {a.problem_id for a in student.attempts if a.is_correct and a.problem.topic_id == topic.id}
    lessons_total, problems_total = len(topic.lessons), len(topic.problems)
    steps = lessons_total + problems_total
    done = len(passed) + len(solved)
    return {"topic_id": topic.id, "title": topic.title, "grade": topic.grade,
            "lessons_total": lessons_total, "lessons_passed": len(passed),
            "problems_total": problems_total, "problems_solved": len(solved),
            "percent": round(100 * done / steps) if steps else 0,
            "enrolled": any(e.topic_id == topic.id for e in student.enrollments),
            "passed_lesson_ids": passed}


def student_topic_progress(db: Session, student_id: int, current_user, grade, topic_id):
    student = get_user(db, student_id)
    check_self_or_teacher(current_user, student_id)
    if student.role != "student":
        raise HTTPException(status_code=400, detail="This user is not a student")
    stmt = select(Topic).where(Topic.is_published).order_by(Topic.id)
    if grade is not None:
        stmt = stmt.where(Topic.grade == grade)
    if topic_id is not None:
        stmt = stmt.where(Topic.id == topic_id)
    if grade is None and topic_id is None:     # everything the student has started
        started = {e.topic_id for e in student.enrollments}
        return [topic_progress(t, student) for t in db.scalars(stmt).all() if t.id in started]
    return [topic_progress(t, student) for t in db.scalars(stmt).all()]


# ================= classes with an invite code =================
CODE_LETTERS = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"   # no 0/O and 1/I, easy to read aloud


def new_class_code(db: Session) -> str:
    while True:
        code = "".join(secrets.choice(CODE_LETTERS) for _ in range(6))
        if not db.scalar(select(SchoolClass).where(SchoolClass.code == code)):
            return code


def get_class(db: Session, class_id: int):
    school_class = db.get(SchoolClass, class_id)
    if school_class is None:
        raise HTTPException(status_code=404, detail=f"Class {class_id} not found")
    return school_class


def get_own_class(db: Session, class_id: int, teacher_id: int):
    school_class = get_class(db, class_id)
    if school_class.teacher_id != teacher_id:
        raise HTTPException(status_code=403, detail="Only the teacher of this class can do this")
    return school_class


def create_class(db: Session, teacher_id: int, data):
    check_role(db, teacher_id, "teacher")
    name = data.name.strip()
    if db.scalar(select(SchoolClass).where(SchoolClass.teacher_id == teacher_id,
                                           func.lower(SchoolClass.name) == name.lower())):
        raise HTTPException(status_code=409, detail="You already have a class with this name")
    school_class = SchoolClass(name=name, grade=data.grade, code=new_class_code(db), teacher_id=teacher_id)
    db.add(school_class)
    db.commit()
    db.refresh(school_class)
    return school_class


def list_classes(db: Session, current_user):
    if current_user.role == "teacher":
        return sorted(current_user.classes, key=lambda c: c.name)
    return sorted((m.school_class for m in current_user.memberships), key=lambda c: c.name)


def search_classes(db: Session, query: str):
    """Students find their class by name ("7A"), then enter the code of exactly that class."""
    stmt = (select(SchoolClass).where(SchoolClass.name.ilike(f"%{query.strip()}%"))
            .order_by(SchoolClass.name, SchoolClass.id).limit(20))
    return db.scalars(stmt).all()


def add_member(db: Session, school_class, student_id: int):
    if any(m.student_id == student_id for m in school_class.members):
        raise HTTPException(status_code=409, detail="You are already in this class")
    db.add(ClassMember(class_id=school_class.id, student_id=student_id))
    db.commit()
    db.refresh(school_class)
    return school_class


def join_class(db: Session, student_id: int, data):
    """Join with the code only (any class)."""
    check_role(db, student_id, "student")
    school_class = db.scalar(select(SchoolClass).where(SchoolClass.code == data.code.strip().upper()))
    if school_class is None:
        raise HTTPException(status_code=404, detail="No class with this code. Check it with your teacher")
    return add_member(db, school_class, student_id)


def join_chosen_class(db: Session, class_id: int, student_id: int, data):
    """Join the class chosen in search: the code must belong to this class."""
    check_role(db, student_id, "student")
    school_class = get_class(db, class_id)
    if not secrets.compare_digest(school_class.code, data.code.strip().upper()):
        raise HTTPException(status_code=403, detail="Wrong code for this class. Ask your teacher")
    return add_member(db, school_class, student_id)


def student_class_view(db: Session, class_id: int, student):
    """A student's page of their class: homework with deadlines, the grade's topics and overall progress."""
    school_class = get_class(db, class_id)
    if not any(m.student_id == student.id for m in school_class.members):
        raise HTTPException(status_code=403, detail="You are not in this class")
    solved_ids = solved_problem_ids(db, student.id)
    homework = []
    for a in sorted(school_class.assignments, key=lambda a: a.due_at):
        status, solved, total = assignment_status(a, student.id, solved_ids)
        homework.append({"assignment_id": a.id, "title": a.title, "topic_id": a.topic_id,
                         "topic_title": a.topic.title, "class_id": school_class.id,
                         "class_name": school_class.name, "due_at": a.due_at,
                         "status": status, "solved": solved, "total": total})
    topics = []
    if school_class.grade:
        stmt = select(Topic).where(Topic.is_published, Topic.grade == school_class.grade).order_by(Topic.id)
        topics = [topic_progress(t, student) for t in db.scalars(stmt).all()]
    percent = round(sum(t["percent"] for t in topics) / len(topics)) if topics else 0
    return {"id": school_class.id, "name": school_class.name, "grade": school_class.grade,
            "teacher_name": school_class.teacher_name, "member_count": school_class.member_count,
            "homework": homework, "topics": topics, "percent": percent}


def remove_member(db: Session, class_id: int, student_id: int, current_user):
    school_class = get_class(db, class_id)
    # the teacher can remove anyone; a student can only leave by themselves
    if current_user.id not in (school_class.teacher_id, student_id):
        raise HTTPException(status_code=403, detail="You can't remove other students")
    member = next((m for m in school_class.members if m.student_id == student_id), None)
    if member is None:
        raise HTTPException(status_code=404, detail="This student is not in the class")
    db.delete(member)
    db.commit()


def delete_class(db: Session, class_id: int, teacher_id: int):
    school_class = get_own_class(db, class_id, teacher_id)
    db.delete(school_class)  # its homework stays and becomes homework for the whole topic
    db.commit()


def new_code(db: Session, class_id: int, teacher_id: int):
    school_class = get_own_class(db, class_id, teacher_id)
    school_class.code = new_class_code(db)   # the old code stops working
    db.commit()
    db.refresh(school_class)
    return school_class


def class_detail(db: Session, class_id: int, teacher_id: int):
    school_class = get_own_class(db, class_id, teacher_id)
    homework = sorted(school_class.assignments, key=lambda a: a.due_at)
    members = []
    for member in sorted(school_class.members, key=lambda m: m.student.name):
        student = member.student
        solved_ids = {a.problem_id for a in student.attempts if a.is_correct}
        done = sum(1 for a in homework if assignment_status(a, student.id, solved_ids)[0] == "completed")
        members.append({"student_id": student.id, "name": student.name,
                        "total_score": sum(a.points for a in student.attempts),
                        "solved": len(solved_ids), "homework_done": done, "homework_total": len(homework)})
    members.sort(key=lambda m: -m["total_score"])
    return {"id": school_class.id, "name": school_class.name, "grade": school_class.grade,
            "code": school_class.code, "member_count": len(members), "members": members, "homework": homework}


# ================= mistakes and practice =================
def problem_state(problem, attempts) -> str:
    if any(a.is_correct for a in attempts):
        return "solved"
    if len(attempts) >= problem.max_attempts:
        return "failed"
    return "available"


def student_mistakes(db: Session, student_id: int, current_user):
    student = get_user(db, student_id)
    check_self_or_teacher(current_user, student_id)
    by_problem = defaultdict(list)
    for attempt in sorted(student.attempts, key=lambda a: (a.created_at, a.id)):
        by_problem[attempt.problem_id].append(attempt)

    result = []
    for problem_id, attempts in by_problem.items():
        wrong = [a.answer for a in attempts if not a.is_correct]
        if not wrong:
            continue
        problem = attempts[0].problem
        state = problem_state(problem, attempts)
        result.append({
            "problem_id": problem.id, "topic_id": problem.topic_id, "topic_title": problem.topic.title,
            "question": problem.question, "difficulty": problem.difficulty, "status": state,
            "wrong_answers": wrong, "hint": problem.hint, "graph": problem.graph,
            "correct_answer": problem.answer if state != "available" else None,
        })
    # unfinished and failed problems first: they need work
    order = {"available": 0, "failed": 1, "solved": 2}
    return sorted(result, key=lambda m: (order[m["status"]], m["problem_id"]))


def practice(db: Session, problem_id: int, student_id: int, data):
    """Try a finished problem again for practice: nothing is saved and no points are given."""
    problem = get_problem(db, problem_id)
    check_role(db, student_id, "student")
    attempts = db.scalars(select(Attempt).where(Attempt.problem_id == problem_id,
                                                Attempt.student_id == student_id)).all()
    if problem_state(problem, attempts) == "available":
        raise HTTPException(status_code=409, detail="Use your normal attempts first")
    is_correct = answers_match(data.answer, problem.answer)
    message = "Correct! Well done." if is_correct else "Not yet. Compare with the correct answer."
    return {"is_correct": is_correct, "message": message, "correct_answer": problem.answer}


# ================= achievements and activity =================
ACHIEVEMENTS = [
    ("first_step", "First step", "Solve your first problem", 1),
    ("ten_solved", "Ten in the bag", "Solve 10 problems", 10),
    ("sharp_eye", "Sharp eye", "Solve 5 problems on the first try", 5),
    ("streak", "On a roll", "Give 3 correct answers in a row", 3),
    ("hard_nut", "Hard nut", "Solve a hard problem", 1),
    ("topic_master", "Topic master", "Solve every problem in a topic", 1),
    ("on_time", "Right on time", "Finish a homework before the deadline", 1),
]


def student_achievements(db: Session, student_id: int, current_user):
    student = get_user(db, student_id)
    check_self_or_teacher(current_user, student_id)
    attempts = sorted(student.attempts, key=lambda a: (a.created_at, a.id))
    correct = [a for a in attempts if a.is_correct]
    solved_ids = {a.problem_id for a in correct}

    best_streak = streak = 0
    for attempt in attempts:
        streak = streak + 1 if attempt.is_correct else 0
        best_streak = max(best_streak, streak)

    topics_done = sum(1 for e in student.enrollments
                      if e.topic.problems and all(p.id in solved_ids for p in e.topic.problems))

    solved_at = {a.problem_id: as_utc(a.created_at) for a in correct}
    on_time = 0
    for assignment in visible_assignments(student):
        ids = assignment.problem_ids
        if ids and all(i in solved_at for i in ids) and max(solved_at[i] for i in ids) <= as_utc(assignment.due_at):
            on_time += 1

    progress = {
        "first_step": len(solved_ids),
        "ten_solved": len(solved_ids),
        "sharp_eye": sum(1 for a in correct if a.attempt_number == 1),
        "streak": best_streak,
        "hard_nut": sum(1 for a in correct if a.problem.difficulty == "hard"),
        "topic_master": topics_done,
        "on_time": on_time,
    }
    return [{"key": key, "title": title, "description": description, "goal": goal,
             "progress": min(progress[key], goal), "earned": progress[key] >= goal}
            for key, title, description, goal in ACHIEVEMENTS]


def student_activity(db: Session, student_id: int, current_user, days: int):
    student = get_user(db, student_id)
    check_self_or_teacher(current_user, student_id)
    today = now().date()
    first = today - timedelta(days=days - 1)
    counts = {first + timedelta(days=i): {"attempts": 0, "solved": 0} for i in range(days)}
    for attempt in student.attempts:
        day = as_utc(attempt.created_at).date()
        if day in counts:
            counts[day]["attempts"] += 1
            counts[day]["solved"] += int(attempt.is_correct)
    return [{"day": day, **values} for day, values in counts.items()]
