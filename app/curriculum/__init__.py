"""Ready-made course: grades 5-11, 10 topics each.

Every topic has lessons (key terms, notes, a mini test) and 3 homework problems (easy, medium, hard).
Videos are not included: a teacher pastes a YouTube link for each lesson on the site.
Loaded into the database by `python -m app.load_curriculum`.
"""


def q(question, right, *wrong, why=None):
    """A test question. The right answer is written first; the loader mixes the options."""
    return {"question": question, "right": right, "wrong": list(wrong), "why": why}


def lesson(title, terms, notes, quiz):
    return {"title": title, "terms": terms.strip(), "notes": notes.strip(), "quiz": quiz}


def topic(title, description, lessons, problems):
    """problems: three (question, answer, hint) tuples - easy, medium, hard."""
    return {"title": title, "description": description, "lessons": lessons, "problems": problems}


from app.curriculum import grade5, grade6, grade7, grade8, grade9, grade10, grade11  # noqa: E402

GRADES = {5: grade5.GRADE, 6: grade6.GRADE, 7: grade7.GRADE, 8: grade8.GRADE,
          9: grade9.GRADE, 10: grade10.GRADE, 11: grade11.GRADE}
