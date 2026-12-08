// One topic, like a small course: lessons (key terms, video, notes, mini test), then homework.
// Address: #/topic/5 (first lesson), #/topic/5/2 (lesson 2), #/topic/5/homework, #/topic/5/leaderboard.

let quizShown = null;   // the last checked mini test: { lessonId, answers, result }

async function viewTopic(id, step) {
  const topic = await api(`/topics/${id}`);
  const isOwner = Boolean(me && me.id === topic.teacher_id);
  const isStudent = Boolean(me && me.role === "student");
  const [lessons, progressList] = await Promise.all([
    api(`/topics/${id}/lessons`),
    isStudent && topic.is_published ? api(`/users/${me.id}/topic-progress?topic_id=${id}`) : [],
  ]);
  const progress = progressList[0] || null;
  const passed = new Set(progress ? progress.passed_lesson_ids : []);
  if (!step) step = lessons.length ? "1" : "homework";

  const nav = lessons.map((l, i) => {
    const done = passed.has(l.id);
    return `<a href="#/topic/${id}/${i + 1}" ${step === String(i + 1) ? 'aria-current="page"' : ""}>
      <span class="dot ${done ? "done" : ""}" aria-label="${done ? "passed" : "not passed"}">${done ? "✓" : ""}</span>
      ${esc(l.title)}</a>`;
  }).join("");
  const navLink = (key, icon, cls, text) =>
    `<a href="#/topic/${id}/${key}" ${step === key ? 'aria-current="page"' : ""}><span class="dot ${cls}">${icon}</span>${text}</a>`;

  let main;
  if (step === "homework") main = await homeworkStep(topic, isOwner);
  else if (step === "leaderboard") main = `<div class="box"><h2 style="margin-top:0">Leaderboard</h2>${await leaderboardTab(topic)}</div>`;
  else if (step === "new" && isOwner) main = newLessonForm(topic);
  else {
    const index = Math.min(Math.max(Number(step) || 1, 1), lessons.length) - 1;
    main = lessons.length ? lessonStep(topic, lessons, index, isOwner, passed)
      : `<div class="box"><p class="empty">No lessons in this topic yet.</p></div>`;
  }

  const ownerActions = !isOwner ? "" : `<div class="actions">
      ${topic.is_published ? tag(["Published", "ok"]) : `${tag(["Draft", "warn"])}
        <button class="small" onclick="publishTopic(${topic.id})">Publish topic</button>`}
      <button class="danger small" onclick="deleteTopic(${topic.id})">Delete topic</button></div>
    <p id="topic-msg" class="msg"></p>`;

  app.innerHTML = `
    <header class="topic-head g${topic.grade}">
      <p class="crumbs"><a href="#/">Courses</a><span aria-hidden="true">›</span>
        <a href="#/grade/${topic.grade}">Grade ${topic.grade}</a><span aria-hidden="true">›</span><span>${esc(topic.title)}</span></p>
      <h1>${esc(topic.title)}</h1>
      <p class="lead">${esc(topic.description || "")}</p>
      ${progress ? slider(progress.percent, `${progress.lessons_passed} of ${progress.lessons_total} lessons, ` +
        `${progress.problems_solved} of ${progress.problems_total} problems`) : ""}
      ${!me ? `<p class="meta"><a href="#/login">Log in</a> to save your progress.</p>` : ""}
      ${ownerActions}
    </header>
    <div class="course">
      <nav class="course-nav" aria-label="Lessons">
        <p>Lessons</p>${nav || `<span class="meta" style="padding:0 10px">No lessons yet</span>`}
        ${isOwner ? navLink("new", "+", "", "Add a lesson") : ""}
        <hr><p>Practice</p>
        ${navLink("homework", "✎", "hw", "Homework")}
        ${navLink("leaderboard", "★", "star", "Leaderboard")}
      </nav>
      <section class="course-main">${main}</section>
    </div>`;
  drawGraphs();
}


// ===================== one lesson =====================

function lessonStep(topic, lessons, index, isOwner, passed) {
  const lesson = lessons[index];
  const next = index + 1 < lessons.length
    ? `<a class="button" href="#/topic/${topic.id}/${index + 2}">Next lesson →</a>`
    : `<a class="button" href="#/topic/${topic.id}/homework">Go to homework →</a>`;
  return `
    <div class="box lesson-head">
      <p class="eyebrow">Lesson ${index + 1} of ${lessons.length}${passed.has(lesson.id) ? " · passed ✓" : ""}</p>
      <h2>${esc(lesson.title)}</h2>
    </div>
    <div class="box"><h3>Key terms</h3>${termCards(lesson.terms)}</div>
    ${videoPlayer(lesson, topic)}
    <details class="notes">
      <summary><span class="note-icon" aria-hidden="true">✎</span>Lesson notes</summary>
      <article class="theory">${lesson.notes ? renderTheory(lesson.notes) : `<p class="empty">No notes yet.</p>`}</article>
    </details>
    <div class="box" id="quiz">${quizBox(lesson, next)}</div>
    ${isOwner ? lessonEditor(topic, lesson) : ""}`;
}

function quizBox(lesson, next) {
  const shown = quizShown && quizShown.lessonId === lesson.id ? quizShown : null;
  if (!lesson.questions.length) {
    return `<h3>Mini test</h3><p class="meta">This lesson has no test.</p>
      ${me && me.role === "student" ? `<button onclick="sendQuiz(event, ${lesson.id})">Mark as done</button>` : ""}
      <div class="actions">${next}</div>`;
  }
  const questions = lesson.questions.map((q, i) => {
    const r = shown && shown.result.results[i];
    const options = q.options.map((option, j) => {
      let cls = "", mark = "";
      if (r && j === r.correct) { cls = "right"; mark = "Right answer"; }
      else if (r && j === r.chosen) { cls = "wrong"; mark = "Your answer"; }
      const checked = shown && shown.answers[i] === j ? "checked" : "";
      return `<label class="option ${cls}"><input type="radio" name="q${i}" value="${j}" ${checked} ${r ? "disabled" : ""}>
        <span>${inlineText(option)}</span>${mark ? `<span class="mark">${mark}</span>` : ""}</label>`;
    }).join("");
    const why = r && !r.is_correct && r.explanation ? `<p class="why">${inlineText(r.explanation)}</p>` : "";
    return `<fieldset class="quiz-q" style="border:0;margin:0;padding-left:0;padding-right:0">
      <p>${i + 1}. ${inlineText(q.question)}</p><div class="options">${options}</div>${why}</fieldset>`;
  }).join("");

  let footer = `<div class="actions"><button>Check answers</button></div><p id="quiz-msg" class="msg"></p>`;
  if (shown) {
    const { score, total, passed, saved, best_score } = shown.result;
    footer = `<div class="result ${passed ? "ok" : "bad"}">
      <div><b>${score} of ${total}</b><br><span class="meta">${passed ? "Lesson passed. Well done!" :
        "Not yet: 2 of 3 right answers pass the lesson. Read the notes and try again."}
        ${saved ? ` Best result: ${best_score} of ${total}.` : " Log in as a student to save the result."}</span></div>
      <div class="actions"><button type="button" class="quiet" onclick="retryQuiz()">Try again</button>${passed ? next : ""}</div>
    </div>`;
  }
  return `<h3>Mini test</h3><p class="meta">Check yourself: ${plural(lesson.questions.length, "question")} about this lesson.</p>
    <form onsubmit="sendQuiz(event, ${lesson.id})">${questions}${footer}</form>`;
}

async function sendQuiz(event, lessonId) {
  event.preventDefault();
  const form = event.target.closest("form");
  const count = form ? form.querySelectorAll(".quiz-q").length : 0;
  const answers = [];
  for (let i = 0; i < count; i++) {
    const picked = form.querySelector(`input[name="q${i}"]:checked`);
    answers.push(picked ? Number(picked.value) : null);
  }
  if (answers.includes(null)) return setMsg("quiz-msg", "Choose an answer for every question.", "error");
  try {
    const result = await post(`/lessons/${lessonId}/quiz`, { answers });
    quizShown = { lessonId, answers, result };
    keepScroll = true;
    await router();
  } catch (err) { setMsg("quiz-msg", err.message, "error"); }
}

function retryQuiz() {
  quizShown = null;
  keepScroll = true;
  router();
}


// ===================== the teacher edits lessons =====================

function lessonFields(lesson = {}) {
  const link = lesson.video_id ? `https://youtu.be/${lesson.video_id}` : "";
  return `
    <div class="form-grid">
      <label>Title <input name="title" required minlength="3" maxlength="120" value="${esc(lesson.title || "")}"></label>
      <label>YouTube link (optional) <input name="url" value="${esc(link)}" placeholder="https://www.youtube.com/watch?v=..."></label>
    </div>
    <label>Key terms, one per line: <code>Term — what it means</code>
      <textarea name="terms" rows="4" class="mono">${esc(lesson.terms || "")}</textarea></label>
    <label>Lesson notes: <code>## Heading</code>, <code>- list item</code>, <code>**bold**</code>, formulas <code>$x^2$</code>, <code>$$...$$</code>
      <textarea name="notes" rows="8" class="mono">${esc(lesson.notes || "")}</textarea></label>`;
}

function lessonEditor(topic, lesson) {
  return `<details class="box teacher-box">
    <summary>Edit this lesson (only you see this)</summary>
    <form onsubmit="saveLesson(event, ${lesson.id})" style="margin-top:14px">
      ${lessonFields(lesson)}
      <div class="actions"><button>Save lesson</button>
        <button type="button" class="danger" onclick="deleteLesson(${lesson.id}, ${topic.id})">Delete lesson</button></div>
      <p id="lesson-msg" class="msg"></p>
    </form>
    <h3 style="margin-top:22px">Test questions</h3>
    <ol class="q-list">${lesson.questions.map(q => `<li>${inlineText(q.question)}
      <span class="meta">(${q.options.map(o => esc(o)).join(" / ")})</span>
      <button class="quiet small" onclick="deleteQuestion(${q.id})">Delete</button></li>`).join("")
      || `<li class="empty">No questions yet.</li>`}</ol>
    <form class="panel" onsubmit="addQuestion(event, ${lesson.id})" style="margin-top:12px">
      <label>New question <input name="question" required minlength="3"></label>
      <div class="form-grid" style="margin-top:12px">
        <label>Right answer <input name="correct" required></label>
        <label>Wrong answer <input name="wrong1" required></label>
        <label>Wrong answer <input name="wrong2"></label>
      </div>
      <label>Explanation for a wrong answer (optional) <input name="explanation"></label>
      <div class="actions"><button>Add question</button></div>
      <p id="question-msg" class="msg"></p>
    </form>
  </details>`;
}

function newLessonForm(topic) {
  return `<div class="box"><h2 style="margin-top:0">Add a lesson</h2>
    <form onsubmit="addLesson(event, ${topic.id})">${lessonFields()}
      <div class="actions"><button>Add lesson</button></div><p id="lesson-msg" class="msg"></p></form></div>`;
}

function lessonBody(form) {
  const body = formJSON(form);
  for (const key of ["terms", "notes"]) if (!body[key].trim()) body[key] = null;
  return body;
}

async function addLesson(event, topicId) {
  event.preventDefault();
  try {
    await post(`/topics/${topicId}/lessons`, lessonBody(event.target));
    const lessons = await api(`/topics/${topicId}/lessons`);
    location.hash = `#/topic/${topicId}/${lessons.length}`;
  } catch (err) { setMsg("lesson-msg", err.message, "error"); }
}

async function saveLesson(event, lessonId) {
  event.preventDefault();
  try {
    await api(`/lessons/${lessonId}`, { method: "PATCH", body: JSON.stringify(lessonBody(event.target)) });
    keepScroll = true;
    await router();
  } catch (err) { setMsg("lesson-msg", err.message, "error"); }
}

async function deleteLesson(lessonId, topicId) {
  if (!confirm("Delete this lesson with its test?")) return;
  try { await api(`/lessons/${lessonId}`, { method: "DELETE" }); location.hash = `#/topic/${topicId}`; router(); }
  catch (err) { setMsg("lesson-msg", err.message, "error"); }
}

async function addQuestion(event, lessonId) {
  event.preventDefault();
  const f = formJSON(event.target);
  const body = { question: f.question, correct: f.correct, wrong: [f.wrong1, f.wrong2].filter(w => w.trim()),
                 explanation: f.explanation.trim() || null };
  try { await post(`/lessons/${lessonId}/questions`, body); keepScroll = true; await router(); }
  catch (err) { setMsg("question-msg", err.message, "error"); }
}

async function deleteQuestion(questionId) {
  if (!confirm("Delete this question?")) return;
  try { await api(`/questions/${questionId}`, { method: "DELETE" }); keepScroll = true; await router(); }
  catch (err) { alert(err.message); }
}


// ===================== homework step =====================

async function homeworkStep(topic, isOwner) {
  if (isOwner) {
    return `<div class="box"><h2 style="margin-top:0">Problems</h2>${await ownerProblems(topic)}</div>
      <div class="box"><h2 style="margin-top:0">Homework with a deadline</h2>${await ownerHomework(topic)}</div>`;
  }
  if (me && me.role === "student") {
    const mine = (await api(`/users/${me.id}/assignments`)).filter(h => h.topic_id === topic.id);
    const deadlines = mine.length ? `<div class="box"><h2 style="margin-top:0">Deadlines from your teacher</h2>
      ${mine.map(deadlineRow).join("")}</div>` : "";
    return `${deadlines}<div class="box"><h2 style="margin-top:0">Homework problems</h2>${await studentProblems(topic)}</div>`;
  }
  return `<div class="box"><h2 style="margin-top:0">Homework problems</h2>${await publicProblems(topic)}</div>`;
}

// one homework with its deadline (used on several pages)
function deadlineRow(h) {
  const kind = h.status === "completed" ? "done" : h.status === "overdue" ? "late" : "";
  return `<div class="deadline">
    ${dateChip(h.due_at, kind)}
    <div><a class="row-title" href="#/topic/${h.topic_id}/homework">${esc(h.title)}</a>
      <div class="meta">${esc(h.topic_title)} · due ${fmtDate(h.due_at)}</div>${bar(h.solved, h.total)}</div>
    <div class="deadline-side">${tag(HOMEWORK_STATUS[h.status])}
      <span class="meta">${h.solved} of ${h.total} solved${h.status === "completed" ? "" : ` · ${timeLeft(h.due_at)}`}</span></div>
  </div>`;
}

// ===================== homework problems =====================

// guest or another teacher: read-only list
async function publicProblems(topic) {
  const problems = await api(`/topics/${topic.id}/problems`);
  const hint = me ? "" : `<p class="lead"><a href="#/login">Log in as a student</a> to solve these problems.</p>`;
  return `${hint}
    <ul class="rows">${problems.map((p, i) => `
      <li><div class="row-head"><span class="num">№ ${i + 1}</span>
        <span>${esc(p.question)}</span>${level(p.difficulty)}<span class="meta">${p.points} points</span></div>
        ${graphBox(p.graph)}</li>`).join("")
      || `<li class="empty">No problems yet.</li>`}</ul>`;
}

// student: enroll, then solve
async function studentProblems(topic) {
  let problems;
  try {
    problems = await api(`/topics/${topic.id}/my-problems`);
  } catch (err) {
    if (err.status === 403) {                       // not enrolled yet
      return `<p class="meta">Start the topic to solve its problems. Passing a lesson test starts it too.</p>
        <button onclick="enroll(${topic.id})">Start the topic</button>
        <p id="enroll-msg" class="msg"></p>`;
    }
    throw err;
  }

  return `<p class="meta">Medium problems open after all easy ones are solved, hard ones after medium.
      Stuck? Go back to the <a href="#/topic/${topic.id}/1">lessons</a>.</p>
    <ul class="rows">${problems.map((p, i) => {
      const fresh = lastResult && lastResult.problemId === p.id;
      const result = fresh ? `<p class="msg ${lastResult.kind}">${esc(lastResult.text)}</p>` : "";
      const form = p.status === "available" ? `
        <form class="answer" onsubmit="submitAnswer(event, ${p.id})">
          <input name="answer" required placeholder="Your answer" aria-label="Answer to problem ${i + 1}">
          <button>Check</button>
        </form>` : "";
      const glow = fresh && lastResult.kind === "ok" ? ' class="just-solved"' : "";
      return `<li${glow}>
        <div class="row-head"><span class="num">№ ${i + 1}</span>
          <span>${esc(p.question)}</span></div>
        ${p.status === "locked" ? "" : graphBox(p.graph)}
        <div class="row-head meta">
          ${tag(PROBLEM_STATUS[p.status])} ${level(p.difficulty)} <span>${p.points} points</span>
          <span>attempts ${p.attempts_used} of ${p.max_attempts}</span>
          ${p.assignment_id ? `<span>homework</span>` : ""}
          ${p.status === "failed" ? `<a href="#/mistakes">Work on this mistake</a>` : ""}
        </div>${form}${result}</li>`;
    }).join("") || `<li class="empty">No problems yet.</li>`}</ul>`;
}

async function enroll(topicId) {
  try { await post(`/topics/${topicId}/enrollments`); keepScroll = true; router(); }
  catch (err) { setMsg("enroll-msg", err.message, "error"); }
}

async function submitAnswer(event, problemId) {
  event.preventDefault();
  const { answer } = formJSON(event.target);
  try {
    const r = await post(`/problems/${problemId}/attempts`, { answer });
    let text = r.message;
    if (r.hint) text += ` Hint: ${r.hint}`;
    if (r.correct_answer) text += ` Correct answer: ${r.correct_answer}`;
    lastResult = { problemId, text, kind: r.is_correct ? "ok" : "error" };
  } catch (err) {
    lastResult = { problemId, text: err.message, kind: "error" };
  }
  keepScroll = true;
  await router();                                   // reload the page to show new statuses
}

// teacher who owns the topic: results table and a form for new problems
async function ownerProblems(topic) {
  const [problems, stats] = await Promise.all([
    api(`/topics/${topic.id}/problems`),
    api(`/topics/${topic.id}/stats`),
  ]);
  return `
    <div class="table-wrap"><table>
      <tr><th>№</th><th>Question</th><th>Level</th><th>Tried</th><th>Solved</th><th>Success</th><th></th></tr>
      ${problems.map((p, i) => {
        const s = stats.problems.find(x => x.problem_id === p.id) || {};
        const graph = p.graph ? `<div class="meta">graph: y = ${esc(p.graph)}</div>` : "";
        return `<tr><td>${i + 1}</td><td>${esc(p.question)}${graph}</td><td>${level(p.difficulty)}</td>
          <td>${s.students_tried ?? 0}</td><td>${s.students_solved ?? 0}</td><td>${s.success_rate ?? 0}%</td>
          <td><button class="quiet small" onclick="deleteProblem(${p.id})">Delete</button></td></tr>`;
      }).join("") || `<tr><td colspan="7" class="empty">No problems yet. Add the first one below.</td></tr>`}
    </table></div>
    <p class="meta">Students enrolled: ${stats.enrolled_students}</p>

    <h3 style="margin-top:20px">Add a problem</h3>
    <form class="panel form-grid" onsubmit="addProblem(event, ${topic.id})">
      <label class="wide">Question <textarea name="question" required minlength="5"></textarea></label>
      <label>Correct answer <input name="answer" required></label>
      <label>Level <select name="difficulty">
        <option value="easy">Easy</option><option value="medium">Medium</option><option value="hard">Hard</option></select></label>
      <label>Points <input name="points" type="number" min="1" max="100" value="10"></label>
      <label>Attempts <input name="max_attempts" type="number" min="1" max="5" value="3"></label>
      <label class="wide">Hint (optional) <input name="hint"></label>
      <label class="wide">Graph (optional): a function of x, for example 2*x - 4 or x^2 - 3
        <input name="graph" placeholder="2*x - 4" oninput="previewGraph(this.value)"></label>
      <div id="graph-preview" class="wide"></div>
      <div><button>Add problem</button></div>
    </form>
    <p id="problem-msg" class="msg"></p>`;
}

async function publishTopic(id) {
  try { await post(`/topics/${id}/publish`); router(); }
  catch (err) { setMsg("topic-msg", err.message, "error"); }
}

async function deleteTopic(id) {
  if (!confirm("Delete this topic?")) return;
  try { await api(`/topics/${id}`, { method: "DELETE" }); location.hash = "#/dashboard"; }
  catch (err) { setMsg("topic-msg", err.message, "error"); }
}

async function addProblem(event, topicId) {
  event.preventDefault();
  const body = formJSON(event.target);
  body.points = Number(body.points);
  body.max_attempts = Number(body.max_attempts);
  if (!body.hint) delete body.hint;
  if (!body.graph) delete body.graph;
  else body.graph = body.graph.trim().replace(/^y\s*=\s*/, "");
  try { await post(`/topics/${topicId}/problems`, body); router(); }
  catch (err) { setMsg("problem-msg", err.message, "error"); }
}

async function deleteProblem(id) {
  if (!confirm("Delete this problem?")) return;
  try { await api(`/problems/${id}`, { method: "DELETE" }); router(); }
  catch (err) { setMsg("topic-msg", err.message, "error"); }
}



// ===================== homework with a deadline (teacher) =====================

async function ownerHomework(topic) {
  const [problems, list, classes] = await Promise.all([
    api(`/topics/${topic.id}/problems`),
    api(`/topics/${topic.id}/assignments`),
    api("/classes"),
  ]);
  const assigned = new Set(list.flatMap(a => a.problem_ids));
  const numberOf = id => problems.findIndex(p => p.id === id) + 1;

  const rows = list.map(a => `
    <li><div class="row-head"><span class="row-title">${esc(a.title)}</span>
      <span class="meta">due ${fmtDate(a.due_at)}, № ${a.problem_ids.map(numberOf).join(", №")},
        ${a.class_name ? `class ${esc(a.class_name)}` : "everyone enrolled"}</span>
      <button class="quiet small" onclick="showReport(${a.id})">Show report</button>
      <button class="quiet small" onclick="deleteHomework(${a.id})">Delete</button></div>
      <div id="report-${a.id}"></div></li>`).join("") || `<li class="empty">No homework yet.</li>`;

  const form = !topic.is_published
    ? `<p class="meta">Publish the topic to give homework.</p>`
    : `<form class="panel" onsubmit="addHomework(event, ${topic.id})">
      <div class="form-grid">
        <label>Title <input name="title" required minlength="3"></label>
        <label>Deadline <input name="due" type="datetime-local" required></label>
        <label>For <select name="class_id">
          <option value="">Everyone enrolled in the topic</option>
          ${classes.map(c => `<option value="${c.id}">Class ${esc(c.name)} (${plural(c.member_count, "student")})</option>`).join("")}
        </select></label>
      </div>
      <p class="meta">Problems (each problem can be in one homework only):</p>
      <div class="checks">${problems.map((p, i) => `
        <label><input type="checkbox" name="problem" value="${p.id}" ${assigned.has(p.id) ? "disabled" : ""}>
          № ${i + 1}${assigned.has(p.id) ? " (in homework)" : ""}</label>`).join("") || `<span class="empty">Add problems first.</span>`}
      </div>
      <div class="actions"><button>Give homework</button></div>
      <p id="homework-msg" class="msg"></p>
    </form>`;

  return `<ul class="rows">${rows}</ul><h3 style="margin-top:20px">Give homework</h3>${form}`;
}

async function addHomework(event, topicId) {
  event.preventDefault();
  const form = new FormData(event.target);
  const body = {
    title: form.get("title"),
    due_at: new Date(form.get("due")).toISOString(),   // local time -> UTC for the server
    problem_ids: form.getAll("problem").map(Number),
    class_id: form.get("class_id") ? Number(form.get("class_id")) : null,
  };
  if (body.problem_ids.length === 0) return setMsg("homework-msg", "Choose at least one problem.", "error");
  try { await post(`/topics/${topicId}/assignments`, body); router(); }
  catch (err) { setMsg("homework-msg", err.message, "error"); }
}

async function deleteHomework(id) {
  if (!confirm("Delete this homework? Its problems stay in the topic.")) return;
  try { await api(`/assignments/${id}`, { method: "DELETE" }); router(); }
  catch (err) { alert(err.message); }
}

async function showReport(assignmentId) {
  const box = document.getElementById(`report-${assignmentId}`);
  try {
    const r = await api(`/assignments/${assignmentId}/report`);
    box.innerHTML = `<div class="table-wrap"><table>
      <tr><th>Student</th><th>Status</th><th>Solved</th></tr>
      ${r.students.map(s => `<tr><td>${esc(s.name)}</td><td>${tag(HOMEWORK_STATUS[s.status])}</td>
        <td>${s.solved} of ${s.total}</td></tr>`).join("") || `<tr><td colspan="3" class="empty">No students yet.</td></tr>`}
    </table></div>`;
  } catch (err) {
    box.innerHTML = `<p class="msg error">${esc(err.message)}</p>`;
  }
}


// ===================== leaderboard =====================

async function leaderboardTab(topic) {
  const rows = await api(`/topics/${topic.id}/leaderboard`);
  if (rows.length === 0) return `<p class="empty">Nobody has answered yet.</p>`;
  return `<div class="table-wrap"><table>
    <tr><th>Place</th><th>Student</th><th>Points</th><th>Solved</th></tr>
    ${rows.map(r => `<tr${r.rank <= 3 ? ` class="top top-${r.rank}"` : ""}><td><span class="place">${r.rank}</span></td>
      <td>${esc(r.name)}${me && me.id === r.student_id ? " (you)" : ""}</td><td>${r.score}</td><td>${r.solved}</td></tr>`).join("")}
  </table></div>`;
}
