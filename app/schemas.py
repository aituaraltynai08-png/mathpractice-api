# Pydantic schemas: what the API accepts and what it returns.
from datetime import date, datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class Role(str, Enum):
    teacher = "teacher"
    student = "student"


class Difficulty(str, Enum):
    easy = "easy"
    medium = "medium"
    hard = "hard"


class FromDB(BaseModel):
    # lets Pydantic read data straight from SQLAlchemy objects
    model_config = ConfigDict(from_attributes=True)


# ----- auth -----
class RegisterRequest(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", max_length=120)
    password: str = Field(min_length=8, max_length=72)
    role: Role


class LoginRequest(BaseModel):
    email: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ----- users -----


class UserUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=100)
    email: Optional[str] = Field(default=None, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", max_length=120)


class UserOut(FromDB):
    id: int
    name: str
    email: str
    role: Role


# ----- topics -----
class TopicCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: Optional[str] = Field(default=None, max_length=1000)
    grade: int = Field(ge=5, le=11)
    theory: Optional[str] = Field(default=None, max_length=20000)


class TopicUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=3, max_length=100)
    description: Optional[str] = Field(default=None, max_length=1000)
    grade: Optional[int] = Field(default=None, ge=5, le=11)
    theory: Optional[str] = Field(default=None, max_length=20000)


class TopicOut(FromDB):
    id: int
    title: str
    description: Optional[str]
    grade: int
    is_published: bool
    teacher_id: int
    problem_count: int
    lesson_count: int
    theory: Optional[str] = None


class EnrollmentOut(FromDB):
    id: int
    student_id: int
    topic_id: int
    enrolled_at: datetime


# ----- problems -----
GRAPH_PATTERN = r"^[0-9a-z+\-*/^(). ]+$"  # numbers, x, + - * / ^, brackets, sin, sqrt...

class ProblemCreate(BaseModel):
    question: str = Field(min_length=5, max_length=500)
    answer: str = Field(min_length=1, max_length=100)
    difficulty: Difficulty = Difficulty.easy
    points: int = Field(default=10, ge=1, le=100)
    max_attempts: int = Field(default=3, ge=1, le=5)
    hint: Optional[str] = Field(default=None, max_length=300)
    graph: Optional[str] = Field(default=None, max_length=100, pattern=GRAPH_PATTERN,
                                 examples=["2*x - 4"])


class ProblemUpdate(BaseModel):
    question: Optional[str] = Field(default=None, min_length=5, max_length=500)
    answer: Optional[str] = Field(default=None, min_length=1, max_length=100)
    difficulty: Optional[Difficulty] = None
    points: Optional[int] = Field(default=None, ge=1, le=100)
    max_attempts: Optional[int] = Field(default=None, ge=1, le=5)
    hint: Optional[str] = Field(default=None, max_length=300)
    graph: Optional[str] = Field(default=None, max_length=100, pattern=GRAPH_PATTERN)


class ProblemOut(FromDB):
    # no "answer" and no "hint": students must not see them
    id: int
    topic_id: int
    question: str
    difficulty: Difficulty
    points: int
    max_attempts: int
    graph: Optional[str] = None


# ----- attempts -----
class AttemptCreate(BaseModel):
    answer: str = Field(min_length=1, max_length=100)


class AttemptOut(FromDB):
    id: int
    problem_id: int
    student_id: int
    answer: str
    is_correct: bool
    attempt_number: int
    points: int
    created_at: datetime


class AttemptResult(AttemptOut):
    late: bool = False  # answered after the assignment deadline (half points)
    message: str
    attempts_left: int
    hint: Optional[str] = None
    correct_answer: Optional[str] = None  # shown only when all attempts are used


class ResetResult(BaseModel):
    problem_id: int
    deleted_attempts: int


# ----- progress and statistics -----
class GradeInfo(BaseModel):
    grade: int
    about: str
    topic_count: int


class TopicProgress(BaseModel):
    topic_id: int
    title: str
    solved: int
    total_problems: int
    score: int
    max_score: int


class StudentProgress(BaseModel):
    student_id: int
    name: str
    total_score: int
    topics: list[TopicProgress]


class LeaderboardEntry(BaseModel):
    rank: int
    student_id: int
    name: str
    score: int
    solved: int


class ProblemStats(BaseModel):
    problem_id: int
    question: str
    total_attempts: int
    students_tried: int
    students_solved: int
    success_rate: float


class TopicStats(BaseModel):
    topic_id: int
    title: str
    enrolled_students: int
    problems: list[ProblemStats]


# ----- assignments (homework with a deadline) -----
class AssignmentCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    due_at: datetime = Field(description="Deadline, e.g. 2026-12-01T18:00:00+05:00")
    problem_ids: list[int] = Field(min_length=1, max_length=50)
    class_id: Optional[int] = Field(default=None, description="Give it to one class only; empty = all enrolled")


class AssignmentUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=3, max_length=100)
    due_at: Optional[datetime] = None


class AssignmentOut(FromDB):
    id: int
    topic_id: int
    title: str
    due_at: datetime
    problem_ids: list[int]
    class_id: Optional[int] = None
    class_name: Optional[str] = None


class AssignmentStatus(str, Enum):
    not_started = "not_started"
    in_progress = "in_progress"
    completed = "completed"
    overdue = "overdue"


class StudentAssignment(BaseModel):
    assignment_id: int
    title: str
    topic_id: int
    topic_title: str
    class_id: Optional[int] = None
    class_name: Optional[str] = None
    due_at: datetime
    status: AssignmentStatus
    solved: int
    total: int


class ReportRow(BaseModel):
    student_id: int
    name: str
    status: AssignmentStatus
    solved: int
    total: int


class AssignmentReport(BaseModel):
    assignment_id: int
    title: str
    due_at: datetime
    students: list[ReportRow]


# ----- problems as one student sees them (with levels) -----
class ProblemStatus(str, Enum):
    locked = "locked"        # previous level is not finished yet
    available = "available"  # can be solved
    solved = "solved"
    failed = "failed"        # all attempts used without a correct answer


class StudentProblem(BaseModel):
    id: int
    question: str
    difficulty: Difficulty
    points: int
    status: ProblemStatus
    attempts_used: int
    max_attempts: int
    assignment_id: Optional[int]
    graph: Optional[str] = None


# ----- lessons: key terms, video, notes and a mini test -----
class LessonCreate(BaseModel):
    title: str = Field(min_length=3, max_length=120)
    url: Optional[str] = Field(default=None, max_length=300, examples=["https://www.youtube.com/watch?v=VIDEO_ID"])
    terms: Optional[str] = Field(default=None, max_length=5000, examples=["Numerator — the number above the line"])
    notes: Optional[str] = Field(default=None, max_length=20000)


class LessonUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=3, max_length=120)
    url: Optional[str] = Field(default=None, max_length=300, description="Empty text removes the video")
    terms: Optional[str] = Field(default=None, max_length=5000)
    notes: Optional[str] = Field(default=None, max_length=20000)


class QuestionCreate(BaseModel):
    question: str = Field(min_length=3, max_length=500)
    correct: str = Field(min_length=1, max_length=200, examples=["3/4"])
    wrong: list[str] = Field(min_length=1, max_length=4, examples=[["2/6", "1/2"]])
    explanation: Optional[str] = Field(default=None, max_length=500)


class QuestionOut(FromDB):
    """A test question as students see it: without the right answer."""
    id: int
    question: str
    options: list[str]


class LessonOut(FromDB):
    id: int
    topic_id: int
    title: str
    video_id: Optional[str] = None
    terms: Optional[str] = None
    notes: Optional[str] = None
    position: int
    questions: list[QuestionOut]


class QuizAnswers(BaseModel):
    answers: list[Optional[int]] = Field(max_length=20, description="Chosen option index for every question")


class QuestionResult(BaseModel):
    question_id: int
    chosen: Optional[int]
    correct: int
    is_correct: bool
    explanation: Optional[str] = None


class QuizCheck(BaseModel):
    score: int
    total: int
    passed: bool
    saved: bool          # False for guests: the result is shown but not saved
    best_score: Optional[int] = None
    results: list[QuestionResult]


class GradeInfo(BaseModel):
    grade: int
    about: str
    topic_count: int


class TopicProgress(BaseModel):
    topic_id: int
    title: str
    grade: int
    lessons_total: int
    lessons_passed: int
    problems_total: int
    problems_solved: int
    percent: int
    enrolled: bool
    passed_lesson_ids: list[int]


# ----- classes with an invite code -----
class ClassCreate(BaseModel):
    name: str = Field(min_length=1, max_length=50, examples=["7A"])
    grade: int = Field(ge=5, le=11)


class JoinClass(BaseModel):
    code: str = Field(min_length=4, max_length=8)


class ClassPublic(FromDB):
    """What a student sees in class search: no invite code."""
    id: int
    name: str
    grade: Optional[int] = None
    teacher_name: str
    member_count: int


class ClassOut(FromDB):
    id: int
    name: str
    grade: Optional[int] = None
    code: str
    teacher_id: int
    teacher_name: str
    member_count: int


class StudentClassView(BaseModel):
    id: int
    name: str
    grade: Optional[int]
    teacher_name: str
    member_count: int
    homework: list[StudentAssignment]
    topics: list[TopicProgress]
    percent: int


class ClassMemberRow(BaseModel):
    student_id: int
    name: str
    total_score: int
    solved: int
    homework_done: int
    homework_total: int


class ClassDetail(BaseModel):
    id: int
    name: str
    grade: Optional[int] = None
    code: str
    member_count: int
    members: list[ClassMemberRow]
    homework: list[AssignmentOut]


# ----- mistakes and practice -----
class Mistake(BaseModel):
    problem_id: int
    topic_id: int
    topic_title: str
    question: str
    difficulty: Difficulty
    status: ProblemStatus
    wrong_answers: list[str]
    correct_answer: Optional[str] = None   # shown only when the problem is finished
    hint: Optional[str] = None
    graph: Optional[str] = None


class PracticeCreate(BaseModel):
    answer: str = Field(min_length=1, max_length=100)


class PracticeResult(BaseModel):
    is_correct: bool
    message: str
    correct_answer: str


# ----- achievements and activity -----
class Achievement(BaseModel):
    key: str
    title: str
    description: str
    earned: bool
    progress: int
    goal: int


class ActivityDay(BaseModel):
    day: date
    attempts: int
    solved: int
