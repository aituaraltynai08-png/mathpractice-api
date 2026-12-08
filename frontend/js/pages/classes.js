// Classes: a teacher creates a class (e.g. "7A", grade 7) and shares its code.
// A student finds the class by its name and enters the code of exactly that class.

async function viewClasses() {
  if (!me) { location.hash = "#/login"; return; }
  const classes = await api("/classes");
  if (me.role === "teacher") return teacherClasses(classes);
  return studentClasses(classes);
}

function classCard(c) {
  return `<a class="card g${c.grade || 9}" href="#/class/${c.id}">
    <span class="grade">${esc(c.name)}</span>
    <span class="card-body">
      <span class="card-title">Class ${esc(c.name)}</span>
      <span class="meta">${c.grade ? `Grade ${c.grade} · ` : ""}${plural(c.member_count, "student")}</span>
      ${c.code ? `<span class="meta">Code <b class="code-inline">${esc(c.code)}</b></span>` : ""}
    </span></a>`;
}

function teacherClasses(classes) {
  app.innerHTML = `
    <h1>Classes</h1>
    <p class="lead">Create a class and give students its code. They find the class by its name and join with the code.
      The topics of the class's grade become their lessons, and you can give homework to the class.</p>
    <div class="cards">${classes.map(classCard).join("") || `<p class="empty">No classes yet.</p>`}</div>
    <h2>Create a class</h2>
    <form class="panel form-grid" onsubmit="createClass(event)" style="max-width:640px">
      <label>Name <input name="name" required maxlength="50" placeholder="7A"></label>
      <label>Grade <select name="grade">${[5, 6, 7, 8, 9, 10, 11].map(g => `<option>${g}</option>`).join("")}</select></label>
      <div><button>Create class</button></div>
    </form>
    <p id="class-msg" class="msg"></p>`;
}

async function studentClasses(classes) {
  const q = new URLSearchParams(location.hash.split("?")[1]).get("q") || "";
  const found = q ? await api(`/classes/search?q=${encodeURIComponent(q)}`) : [];
  const mine = new Set(classes.map(c => c.id));

  const results = !q ? "" : found.map(c => `
    <div class="found">
      <div><span class="row-title">Class ${esc(c.name)}</span>
        <div class="meta">${c.grade ? `Grade ${c.grade} · ` : ""}teacher ${esc(c.teacher_name)} · ${plural(c.member_count, "student")}</div></div>
      ${mine.has(c.id) ? tag(["You are in this class", "ok"]) : `
        <form onsubmit="joinChosenClass(event, ${c.id})">
          <input name="code" required minlength="4" maxlength="8" placeholder="CODE" autocomplete="off"
            aria-label="Code for class ${esc(c.name)}">
          <button>Join</button>
        </form>`}
      <p id="join-msg-${c.id}" class="msg" style="flex-basis:100%;margin:0"></p>
    </div>`).join("") || `<p class="empty">No class “${esc(q)}”. Check the name with your teacher.</p>`;

  app.innerHTML = `
    <h1>My class</h1>
    <p class="lead">Type your class, for example <b>7A</b>, then enter the code your teacher gave you.</p>
    <div class="join-flow">
      <form class="search" onsubmit="searchClass(event)" role="search">
        <input name="q" value="${esc(q)}" placeholder="Your class, e.g. 7A" aria-label="Class name" autocomplete="off">
        <button>Find</button>
      </form>
      ${results}
    </div>
    <h2>My classes</h2>
    <div class="cards">${classes.map(classCard).join("") || `<p class="empty">You are not in a class yet.</p>`}</div>`;
}

function searchClass(event) {
  event.preventDefault();
  const q = formJSON(event.target).q.trim();
  location.hash = q ? `#/classes?q=${encodeURIComponent(q)}` : "#/classes";
}

async function joinChosenClass(event, classId) {
  event.preventDefault();
  try {
    await post(`/classes/${classId}/join`, formJSON(event.target));
    location.hash = `#/class/${classId}`;
  } catch (err) { setMsg(`join-msg-${classId}`, err.message, "error"); }
}

async function createClass(event) {
  event.preventDefault();
  const body = formJSON(event.target);
  body.grade = Number(body.grade);
  try {
    const created = await post("/classes", body);
    location.hash = `#/class/${created.id}`;
  } catch (err) { setMsg("class-msg", err.message, "error"); }
}

async function leaveClass(classId) {
  if (!confirm("Leave this class?")) return;
  try { await api(`/classes/${classId}/members/${me.id}`, { method: "DELETE" }); location.hash = "#/classes"; }
  catch (err) { alert(err.message); }
}


// ===================== one class =====================

async function viewClass(id) {
  if (!me) { location.hash = "#/login"; return; }
  if (me.role === "student") return studentClass(id);
  return teacherClass(id);
}

// the student's class page: lessons of the grade, homework, deadlines and progress
async function studentClass(id) {
  const c = await api(`/classes/${id}/my`);
  const upcoming = c.homework.filter(h => h.status !== "completed");
  const done = c.homework.filter(h => h.status === "completed");
  app.innerHTML = `
    <p class="crumbs"><a href="#/classes">My class</a><span aria-hidden="true">›</span><span>Class ${esc(c.name)}</span></p>
    <section class="grade-banner g${c.grade || 9}">
      <span class="grade-num">${esc(c.name)}</span>
      <div style="flex:1;min-width:240px"><h1>Class ${esc(c.name)}</h1>
        <p>${c.grade ? `Grade ${c.grade} · ` : ""}teacher ${esc(c.teacher_name)} · ${plural(c.member_count, "student")}</p>
        ${slider(c.percent, "My progress in the grade")}</div>
    </section>
    <div class="dash">
      <div class="dash-col">
        <section class="box"><h2>My lessons${c.grade ? ` — grade ${c.grade}` : ""}</h2>
          <div class="units">${c.topics.map((t, i) => unitRow({ ...t, id: t.topic_id, description: "" }, i + 1, t)).join("")
            || `<p class="empty">The teacher hasn't set a grade for this class.</p>`}</div>
        </section>
      </div>
      <div class="dash-col">
        <section class="box"><h2>Homework and deadlines</h2>
          ${upcoming.map(deadlineRow).join("") || `<p class="empty">No homework to do.</p>`}
          ${done.length ? `<details style="margin-top:10px"><summary class="meta" style="cursor:pointer">Done (${done.length})</summary>
            ${done.map(deadlineRow).join("")}</details>` : ""}
        </section>
        <button class="danger" onclick="leaveClass(${c.id})">Leave this class</button>
      </div>
    </div>`;
}

// the teacher's class page: code, students and class homework
async function teacherClass(id) {
  const c = await api(`/classes/${id}`);
  app.innerHTML = `
    <p class="crumbs"><a href="#/classes">Classes</a><span aria-hidden="true">›</span><span>Class ${esc(c.name)}</span></p>
    <h1>Class ${esc(c.name)} ${c.grade ? `<span class="tag brand">Grade ${c.grade}</span>` : ""}</h1>
    <div class="invite">
      <div><span class="meta">Invite code</span><b class="code">${esc(c.code)}</b></div>
      <p class="meta">Students open “My class”, find <b>${esc(c.name)}</b> and enter this code.</p>
      <div class="actions" style="margin:0">
        <button class="quiet" onclick="newCode(${c.id})">New code</button>
        <button class="danger" onclick="deleteClass(${c.id})">Delete class</button>
      </div>
    </div>
    <p id="class-msg" class="msg"></p>

    <div class="box" style="margin-top:20px"><h2 style="margin-top:0">Students</h2>
    <div class="table-wrap"><table>
      <tr><th>Student</th><th>Points</th><th>Solved</th><th>Class homework</th><th></th></tr>
      ${c.members.map(m => `<tr><td>${esc(m.name)}</td><td>${m.total_score}</td><td>${m.solved}</td>
        <td>${m.homework_done} of ${m.homework_total}${bar(m.homework_done, m.homework_total)}</td>
        <td><button class="quiet small" onclick="removeStudent(${c.id}, ${m.student_id})">Remove</button></td></tr>`).join("")
        || `<tr><td colspan="5" class="empty">No students yet. Share the code above.</td></tr>`}
    </table></div></div>

    <div class="box" style="margin-top:20px"><h2 style="margin-top:0">Homework for this class</h2>
    <ul class="rows">${c.homework.map(a => `
      <li><div class="row-head"><a class="row-title" href="#/topic/${a.topic_id}/homework">${esc(a.title)}</a>
        <span class="meta">due ${fmtDate(a.due_at)} · ${plural(a.problem_ids.length, "problem")}</span></div></li>`).join("")
      || `<li class="empty">No homework yet. Open a topic, go to Homework and choose this class.</li>`}
    </ul></div>`;
}

async function newCode(classId) {
  if (!confirm("Make a new code? The old one will stop working.")) return;
  try { await post(`/classes/${classId}/code`); router(); }
  catch (err) { setMsg("class-msg", err.message, "error"); }
}

async function deleteClass(classId) {
  if (!confirm("Delete this class? Its homework will become homework for everyone enrolled in the topic.")) return;
  try { await api(`/classes/${classId}`, { method: "DELETE" }); location.hash = "#/classes"; }
  catch (err) { setMsg("class-msg", err.message, "error"); }
}

async function removeStudent(classId, studentId) {
  if (!confirm("Remove this student from the class?")) return;
  try { await api(`/classes/${classId}/members/${studentId}`, { method: "DELETE" }); router(); }
  catch (err) { setMsg("class-msg", err.message, "error"); }
}
