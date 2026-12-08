# Run: python -m pytest
from tests.conftest import login


def topic_id(client, title):
    return next(t["id"] for t in client.get("/topics").json() if t["title"] == title)


def test_every_grade_has_ten_topics(client):
    grades = client.get("/topics/grades").json()
    assert [g["grade"] for g in grades] == [5, 6, 7, 8, 9, 10, 11]
    assert all(g["topic_count"] >= 10 for g in grades)


def test_login_with_wrong_password(client):
    r = client.post("/auth/login", json={"email": "teacher@mail.kz", "password": "wrong-password"})
    assert r.status_code == 401


def test_only_teachers_create_topics(client, teacher, student):
    data = {"title": "Percents again", "grade": 6}
    assert client.post("/topics", json=data).status_code == 401
    assert client.post("/topics", json=data, headers=student).status_code == 403
    assert client.post("/topics", json=data, headers=teacher).status_code == 201


def test_lessons_have_terms_notes_and_a_test_without_answers(client):
    lessons = client.get(f"/topics/{topic_id(client, 'Linear equations')}/lessons").json()
    assert len(lessons) >= 2
    first = lessons[0]
    assert first["terms"] and first["notes"] and len(first["questions"]) == 3
    assert "correct" not in first["questions"][0]          # students never get the right answer


def test_quiz_guest_and_student(client, student):
    lesson = client.get(f"/topics/{topic_id(client, 'Powers')}/lessons").json()[0]
    count = len(lesson["questions"])
    guest = client.post(f"/lessons/{lesson['id']}/quiz", json={"answers": [0] * count}).json()
    assert guest["saved"] is False
    right = [r["correct"] for r in guest["results"]]
    result = client.post(f"/lessons/{lesson['id']}/quiz", json={"answers": right}, headers=student).json()
    assert result == {**result, "score": count, "passed": True, "saved": True}
    assert client.post(f"/lessons/{lesson['id']}/quiz", json={"answers": [0]}, headers=student).status_code == 400
    me = client.get("/auth/me", headers=student).json()
    progress = client.get(f"/users/{me['id']}/topic-progress?topic_id={lesson['topic_id']}", headers=student).json()[0]
    assert lesson["id"] in progress["passed_lesson_ids"] and progress["enrolled"]


def test_teacher_sets_youtube_video(client, teacher):
    lesson = client.get(f"/topics/{topic_id(client, 'Common fractions')}/lessons").json()[0]
    r = client.patch(f"/lessons/{lesson['id']}", json={"url": "https://youtu.be/aBcDeFgHiJk"}, headers=teacher)
    assert r.json()["video_id"] == "aBcDeFgHiJk"
    bad = client.patch(f"/lessons/{lesson['id']}", json={"url": "https://vimeo.com/123"}, headers=teacher)
    assert bad.status_code == 400
    other = login(client, "teacher2@mail.kz")
    assert client.patch(f"/lessons/{lesson['id']}", json={"url": ""}, headers=other).status_code == 403


def test_find_class_and_join_with_its_code(client, teacher):
    created = client.post("/classes", json={"name": "9C", "grade": 9}, headers=teacher).json()
    s2 = login(client, "student2@mail.kz")
    found = client.get("/classes/search?q=9c", headers=s2).json()
    assert [c["name"] for c in found] == ["9C"] and "code" not in found[0]
    url = f"/classes/{created['id']}/join"
    assert client.post(url, json={"code": "WRONG1"}, headers=s2).status_code == 403
    assert client.post(url, json={"code": created["code"].lower()}, headers=s2).status_code == 200
    assert client.post(url, json={"code": created["code"]}, headers=s2).status_code == 409
    view = client.get(f"/classes/{created['id']}/my", headers=s2).json()
    assert view["grade"] == 9 and len(view["topics"]) == 10


def test_student_class_page_shows_homework(client, student):
    classes = client.get("/classes", headers=student).json()
    view = client.get(f"/classes/{classes[0]['id']}/my", headers=student).json()
    assert len(view["homework"]) == 3 and 0 <= view["percent"] <= 100


def test_fraction_answers_are_accepted(client, student):
    tid = topic_id(client, "Common fractions")
    client.post(f"/topics/{tid}/enrollments", headers=student)
    problems = client.get(f"/topics/{tid}/my-problems", headers=student).json()
    first = next(p for p in problems if p["status"] == "available")       # answer 2/3
    r = client.post(f"/problems/{first['id']}/attempts", json={"answer": "4/6"}, headers=student).json()
    assert r["is_correct"] is True


def test_wrong_answer_goes_to_mistakes(client, student):
    me = client.get("/auth/me", headers=student).json()
    mistakes = client.get(f"/users/{me['id']}/mistakes", headers=student).json()
    assert any(m["topic_title"] == "Linear equations" for m in mistakes)   # from the demo data
