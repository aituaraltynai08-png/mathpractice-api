# Database tables (SQLAlchemy models).
from datetime import datetime
from typing import Optional

from sqlalchemy import (JSON, Boolean, CheckConstraint, DateTime, ForeignKey, Integer, String, Text,
                        UniqueConstraint, func)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class User(Base):
    __tablename__ = "users"
    __table_args__ = (CheckConstraint("role IN ('teacher', 'student')", name="ck_users_role"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(120), unique=True)
    role: Mapped[str] = mapped_column(String(20))
    password_hash: Mapped[str] = mapped_column(String(255))  # never the plain password
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    # one teacher -> many topics
    topics: Mapped[list["Topic"]] = relationship(back_populates="teacher")
    # one student -> many attempts / enrollments (deleted together with the student)
    attempts: Mapped[list["Attempt"]] = relationship(back_populates="student", cascade="all, delete-orphan")
    enrollments: Mapped[list["Enrollment"]] = relationship(back_populates="student", cascade="all, delete-orphan")
    # one teacher -> many classes; one student -> many class memberships
    classes: Mapped[list["SchoolClass"]] = relationship(back_populates="teacher", cascade="all, delete-orphan")
    memberships: Mapped[list["ClassMember"]] = relationship(back_populates="student", cascade="all, delete-orphan")
    quiz_results: Mapped[list["QuizResult"]] = relationship(back_populates="student", cascade="all, delete-orphan")


class Topic(Base):
    __tablename__ = "topics"
    __table_args__ = (
        UniqueConstraint("teacher_id", "title", name="uq_topics_teacher_title"),
        CheckConstraint("grade BETWEEN 5 AND 11", name="ck_topics_grade"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    description: Mapped[Optional[str]] = mapped_column(Text)
    grade: Mapped[int] = mapped_column(Integer)
    is_published: Mapped[bool] = mapped_column(Boolean, default=False)
    # short theory for the topic: text with formulas like $x^2$
    theory: Mapped[Optional[str]] = mapped_column(Text)
    teacher_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="RESTRICT"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    teacher: Mapped["User"] = relationship(back_populates="topics")
    # one topic -> many problems
    problems: Mapped[list["Problem"]] = relationship(back_populates="topic", cascade="all, delete-orphan")
    enrollments: Mapped[list["Enrollment"]] = relationship(back_populates="topic", cascade="all, delete-orphan")
    # one topic -> many assignments
    assignments: Mapped[list["Assignment"]] = relationship(back_populates="topic", cascade="all, delete-orphan")
    # one topic -> many video lessons
    lessons: Mapped[list["Lesson"]] = relationship(back_populates="topic", cascade="all, delete-orphan",
                                                   order_by="Lesson.position, Lesson.id")

    @property
    def problem_count(self) -> int:
        return len(self.problems)

    @property
    def lesson_count(self) -> int:
        return len(self.lessons)


class Problem(Base):
    __tablename__ = "problems"
    __table_args__ = (
        CheckConstraint("difficulty IN ('easy', 'medium', 'hard')", name="ck_problems_difficulty"),
        CheckConstraint("points BETWEEN 1 AND 100", name="ck_problems_points"),
        CheckConstraint("max_attempts BETWEEN 1 AND 5", name="ck_problems_max_attempts"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    topic_id: Mapped[int] = mapped_column(ForeignKey("topics.id", ondelete="CASCADE"))
    question: Mapped[str] = mapped_column(Text)
    answer: Mapped[str] = mapped_column(String(100))
    difficulty: Mapped[str] = mapped_column(String(10), default="easy")
    points: Mapped[int] = mapped_column(Integer, default=10)
    max_attempts: Mapped[int] = mapped_column(Integer, default=3)
    hint: Mapped[Optional[str]] = mapped_column(Text)
    # optional function to draw next to the problem, e.g. "2*x - 4"
    graph: Mapped[Optional[str]] = mapped_column(String(100))
    # a problem can be part of one assignment (or none)
    assignment_id: Mapped[Optional[int]] = mapped_column(ForeignKey("assignments.id", ondelete="SET NULL"))

    topic: Mapped["Topic"] = relationship(back_populates="problems")
    assignment: Mapped[Optional["Assignment"]] = relationship(back_populates="problems")
    # one problem -> many attempts
    attempts: Mapped[list["Attempt"]] = relationship(back_populates="problem", cascade="all, delete-orphan")


class Assignment(Base):
    """Homework: a set of problems from one topic with a deadline."""
    __tablename__ = "assignments"

    id: Mapped[int] = mapped_column(primary_key=True)
    topic_id: Mapped[int] = mapped_column(ForeignKey("topics.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(100))
    due_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    # homework for one class only; NULL = for every student enrolled in the topic
    class_id: Mapped[Optional[int]] = mapped_column(ForeignKey("school_classes.id", ondelete="SET NULL"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    topic: Mapped["Topic"] = relationship(back_populates="assignments")
    school_class: Mapped[Optional["SchoolClass"]] = relationship(back_populates="assignments")
    # one assignment -> many problems (problems stay if the assignment is deleted)
    problems: Mapped[list["Problem"]] = relationship(back_populates="assignment")

    @property
    def problem_ids(self) -> list[int]:
        return [p.id for p in self.problems]

    @property
    def class_name(self) -> Optional[str]:
        return self.school_class.name if self.school_class else None


class Enrollment(Base):
    """Which student studies which topic (students <-> topics, many-to-many)."""
    __tablename__ = "enrollments"
    __table_args__ = (UniqueConstraint("student_id", "topic_id", name="uq_enrollments_student_topic"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    topic_id: Mapped[int] = mapped_column(ForeignKey("topics.id", ondelete="CASCADE"))
    enrolled_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    student: Mapped["User"] = relationship(back_populates="enrollments")
    topic: Mapped["Topic"] = relationship(back_populates="enrollments")


class Attempt(Base):
    __tablename__ = "attempts"

    id: Mapped[int] = mapped_column(primary_key=True)
    problem_id: Mapped[int] = mapped_column(ForeignKey("problems.id", ondelete="CASCADE"))
    student_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    answer: Mapped[str] = mapped_column(String(100))
    is_correct: Mapped[bool] = mapped_column(Boolean)
    attempt_number: Mapped[int] = mapped_column(Integer)
    points: Mapped[int] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    problem: Mapped["Problem"] = relationship(back_populates="attempts")
    student: Mapped["User"] = relationship(back_populates="attempts")


class Lesson(Base):
    """One lesson of a topic: key terms, a YouTube video, a summary (notes) and a mini test."""
    __tablename__ = "lessons"

    id: Mapped[int] = mapped_column(primary_key=True)
    topic_id: Mapped[int] = mapped_column(ForeignKey("topics.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(120))
    video_id: Mapped[Optional[str]] = mapped_column(String(11))  # the 11-character YouTube id, or no video yet
    # key terms, one per line: "Numerator — the number above the line"
    terms: Mapped[Optional[str]] = mapped_column(Text)
    # summary of the lesson (конспект): text with formulas like $x^2$
    notes: Mapped[Optional[str]] = mapped_column(Text)
    position: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    topic: Mapped["Topic"] = relationship(back_populates="lessons")
    # one lesson -> many test questions and many students' results
    questions: Mapped[list["QuizQuestion"]] = relationship(back_populates="lesson", cascade="all, delete-orphan",
                                                           order_by="QuizQuestion.position, QuizQuestion.id")
    results: Mapped[list["QuizResult"]] = relationship(back_populates="lesson", cascade="all, delete-orphan")


class QuizQuestion(Base):
    """A multiple-choice question of a lesson's mini test."""
    __tablename__ = "quiz_questions"

    id: Mapped[int] = mapped_column(primary_key=True)
    lesson_id: Mapped[int] = mapped_column(ForeignKey("lessons.id", ondelete="CASCADE"))
    question: Mapped[str] = mapped_column(Text)
    options: Mapped[list] = mapped_column(JSON)          # ["3/4", "2/6", "1/2"]
    correct: Mapped[int] = mapped_column(Integer)         # index of the right option, never sent to students
    explanation: Mapped[Optional[str]] = mapped_column(Text)
    position: Mapped[int] = mapped_column(Integer, default=0)

    lesson: Mapped["Lesson"] = relationship(back_populates="questions")


class QuizResult(Base):
    """The best result of one student in one lesson's test."""
    __tablename__ = "quiz_results"
    __table_args__ = (UniqueConstraint("lesson_id", "student_id", name="uq_quiz_results_lesson_student"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    lesson_id: Mapped[int] = mapped_column(ForeignKey("lessons.id", ondelete="CASCADE"))
    student_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    best_score: Mapped[int] = mapped_column(Integer)
    total: Mapped[int] = mapped_column(Integer)
    tries: Mapped[int] = mapped_column(Integer, default=1)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(),
                                                 onupdate=func.now())

    lesson: Mapped["Lesson"] = relationship(back_populates="results")
    student: Mapped["User"] = relationship(back_populates="quiz_results")


class SchoolClass(Base):
    """A teacher's class, e.g. "7A". Students join it with an invite code."""
    __tablename__ = "school_classes"
    __table_args__ = (CheckConstraint("grade BETWEEN 5 AND 11", name="ck_school_classes_grade"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    grade: Mapped[Optional[int]] = mapped_column(Integer)   # 5..11; its topics become the class's lessons
    code: Mapped[str] = mapped_column(String(8), unique=True)
    teacher_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    teacher: Mapped["User"] = relationship(back_populates="classes")
    # students <-> classes (many-to-many through class_members)
    members: Mapped[list["ClassMember"]] = relationship(back_populates="school_class", cascade="all, delete-orphan")
    assignments: Mapped[list["Assignment"]] = relationship(back_populates="school_class")

    @property
    def member_count(self) -> int:
        return len(self.members)

    @property
    def teacher_name(self) -> str:
        return self.teacher.name


class ClassMember(Base):
    __tablename__ = "class_members"
    __table_args__ = (UniqueConstraint("class_id", "student_id", name="uq_class_members_class_student"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    class_id: Mapped[int] = mapped_column(ForeignKey("school_classes.id", ondelete="CASCADE"))
    student_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    joined_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    school_class: Mapped["SchoolClass"] = relationship(back_populates="members")
    student: Mapped["User"] = relationship(back_populates="memberships")
