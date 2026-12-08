// "My learning" for students, "My topics" for teachers.

async function viewDashboard() {
  if (!me) { location.hash = "#/login"; return; }
  if (me.role === "teacher") return teacherDashboard();
  return studentDashboard();
}

async function studentDashboard() {
  const [progress, homework, badges, activity, started, classes] = await Promise.all([
    api(`/users/${me.id}/progress`),
    api(`/users/${me.id}/assignments`),
    api(`/users/${me.id}/achievements`),
    api(`/users/${me.id}/activity?days=14`),
    api(`/users/${me.id}/topic-progress`),
    api("/classes"),
  ]);
  const views = await Promise.all(classes.map(c => api(`/classes/${c.id}/my`)));
  const solved = progress.topics.reduce((sum, t) => sum + t.solved, 0);
  const lessonsPassed = started.reduce((sum, t) => sum + t.lessons_passed, 0);
  const upcoming = homework.filter(h => h.status !== "completed");
  const finished = homework.filter(h => h.status === "completed");
  const current = [...started].sort((a, b) => b.percent - a.percent).find(t => t.percent < 100) || started[0];

  const classCards = views.map(v => `
    <a class="class-card" href="#/class/${v.id}">
      <div class="row-head"><span class="row-title">Class ${esc(v.name)}</span>
        ${v.grade ? `<span class="tag brand">Grade ${v.grade}</span>` : ""}</div>
      <span class="meta">Teacher ${esc(v.teacher_name)} · ${plural(v.homework.length, "homework")}</span>
      ${slider(v.percent, "Progress in the grade's topics")}
    </a>`).join("") || `<div class="box"><h3>Join your class</h3>
      <p class="meta">Find your class and enter the code from your teacher to see your homework and deadlines.</p>
      <a class="button" href="#/classes">Find my class</a></div>`;

  app.innerHTML = `
    <section class="welcome">
      <div><h1>Hi, ${esc(me.name.split(" ")[0])}!</h1>
        <p>${upcoming.length ? `You have ${plural(upcoming.length, "homework")} to do.` : "No homework waiting. Nice!"}</p></div>
      ${current ? `<a class="button light" href="#/topic/${current.topic_id}">Continue: ${esc(current.title)} →</a>`
        : `<a class="button light" href="#/">Choose a topic →</a>`}
    </section>

    <div class="stats">
      <div class="stat"><b>${lessonsPassed}</b><span>${lessonsPassed === 1 ? "lesson" : "lessons"} passed</span></div>
      <div class="stat"><b>${solved}</b><span>${solved === 1 ? "problem" : "problems"} solved</span></div>
      <div class="stat"><b>${progress.total_score}</b><span>points</span></div>
      <div class="stat"><b>${badges.filter(b => b.earned).length} of ${badges.length}</b><span>badges</span></div>
    </div>

    <div class="dash">
      <div class="dash-col">
        <section class="box"><h2>Upcoming deadlines</h2>
          ${upcoming.map(deadlineRow).join("") || `<p class="empty">Nothing due. Great job!</p>`}
          ${finished.length ? `<details style="margin-top:10px"><summary class="meta" style="cursor:pointer">
            Done homework (${finished.length})</summary>${finished.map(deadlineRow).join("")}</details>` : ""}
        </section>
        <section class="box"><h2>My lessons</h2>
          <div class="units">${started.map((t, i) => unitRow({ ...t, id: t.topic_id, description: "" }, i + 1, t)).join("")
            || `<p class="empty">You haven't started a topic yet. <a href="#/">Choose your grade</a>.</p>`}</div>
        </section>
        <section class="box"><h2>Activity in the last two weeks</h2>${activityChart(activity)}</section>
      </div>
      <div class="dash-col">
        <section><h2>My class</h2><div class="dash-col">${classCards}</div></section>
        <section class="box"><h2>Badges</h2>
          <div class="badges">${badges.map(b => `
            <div class="badge ${b.earned ? "earned" : ""}">
              <span class="medal" aria-hidden="true">${b.earned ? "★" : "☆"}</span>
              <div><b>${esc(b.title)}</b><span class="meta">${esc(b.description)}</span>
                ${b.earned ? "" : `${bar(b.progress, b.goal)}<span class="meta">${b.progress} of ${b.goal}</span>`}</div>
            </div>`).join("")}</div>
        </section>
      </div>
    </div>`;
}

async function teacherDashboard() {
  const [all, classes] = await Promise.all([api("/topics"), api("/classes")]);
  const topics = all.filter(t => t.teacher_id === me.id);
  const students = classes.reduce((sum, c) => sum + c.member_count, 0);
  const grades = [...new Set(topics.map(t => t.grade))].sort((a, b) => a - b);

  app.innerHTML = `
    <section class="welcome">
      <div><h1>Hello, ${esc(me.name.split(" ")[0])}!</h1>
        <p>Add videos to lessons, give homework to your classes and follow their progress.</p></div>
      <a class="button light" href="#/classes">My classes →</a>
    </section>
    <div class="stats">
      <div class="stat"><b>${topics.length}</b><span>topics</span></div>
      <div class="stat"><b>${topics.reduce((s, t) => s + t.lesson_count, 0)}</b><span>lessons</span></div>
      <div class="stat"><b>${classes.length}</b><span>classes</span></div>
      <div class="stat"><b>${students}</b><span>students in classes</span></div>
    </div>

    <div class="dash">
      <div class="dash-col">
        ${grades.map(g => `<section class="box"><h2>Grade ${g}</h2><div class="units">
          ${topics.filter(t => t.grade === g).map((t, i) => unitRow(t, i + 1, null)).join("")}</div></section>`).join("")
          || `<div class="box"><p class="empty">No topics yet. Create your first one.</p></div>`}
      </div>
      <div class="dash-col">
        <section><h2>Classes</h2><div class="dash-col">${classes.map(c => `
          <a class="class-card" href="#/class/${c.id}">
            <div class="row-head"><span class="row-title">Class ${esc(c.name)}</span>
              ${c.grade ? `<span class="tag brand">Grade ${c.grade}</span>` : ""}</div>
            <span class="meta">${plural(c.member_count, "student")} · code <b class="code-inline">${esc(c.code)}</b></span>
          </a>`).join("") || `<div class="box"><p class="empty">No classes yet. <a href="#/classes">Create one</a>.</p></div>`}
        </div></section>
        <section class="box"><h2>Create a topic</h2>
          <form onsubmit="createTopic(event)" style="display:grid;gap:12px">
            <label>Title <input name="title" required minlength="3"></label>
            <label>Grade <select name="grade">${[5, 6, 7, 8, 9, 10, 11].map(g => `<option>${g}</option>`).join("")}</select></label>
            <label>Description (optional) <input name="description"></label>
            <button>Create topic</button>
          </form>
          <p id="create-msg" class="msg"></p>
        </section>
      </div>
    </div>`;
}

async function createTopic(event) {
  event.preventDefault();
  const body = formJSON(event.target);
  body.grade = Number(body.grade);
  if (!body.description) delete body.description;
  try {
    const topic = await post("/topics", body);
    location.hash = `#/topic/${topic.id}/new`;
  } catch (err) { setMsg("create-msg", err.message, "error"); }
}
