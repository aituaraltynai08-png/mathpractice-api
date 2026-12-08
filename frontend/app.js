// MathPractice frontend: plain JavaScript, talks to the FastAPI backend with fetch.

const app = document.getElementById("app");
let me = null;          // the logged-in user (from GET /auth/me), or null
let flash = "";         // a message to show on the next page (e.g. "session expired")
let lastResult = null;  // result of the last answer, shown under that problem


// ===================== helpers =====================

// One function for every request to the backend.
// Adds the JWT token, turns errors into readable messages.
async function api(path, options = {}) {
  const headers = { "Content-Type": "application/json" };
  const token = localStorage.getItem("token");
  if (token) headers.Authorization = `Bearer ${token}`;

  let res;
  try {
    res = await fetch(API_URL + path, { ...options, headers });
  } catch {
    throw new Error("Can't reach the server. Check your connection and try again.");
  }

  if (res.status === 204) return null;              // deleted, no body
  const data = await res.json().catch(() => null);

  if (!res.ok) {
    if (res.status === 401 && token) {              // token expired or invalid
      flash = "Your session has ended. Please log in again.";
      logout();
    }
    const error = new Error(errorText(data, res.status));
    error.status = res.status;
    throw error;
  }
  return data;
}

function errorText(data, status) {
  if (data && typeof data.detail === "string") return data.detail;
  if (data && Array.isArray(data.detail)) {         // 422 from Pydantic
    return data.detail.map(e => `${e.loc[e.loc.length - 1]}: ${e.msg}`).join("; ");
  }
  return `Request failed (${status})`;
}

// Protects the page from HTML inside user text (XSS)
function esc(value) {
  return String(value ?? "").replace(/[&<>"']/g, ch =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[ch]);
}

function setMsg(id, text, kind = "ok") {
  const el = document.getElementById(id);
  if (el) { el.textContent = text; el.className = `msg ${kind}`; }
}

function formJSON(form) {
  return Object.fromEntries(new FormData(form));
}

function fmtDate(value) {
  return new Date(value).toLocaleString([], { dateStyle: "medium", timeStyle: "short" });
}

const PROBLEM_STATUS = {
  available: ["To solve", "muted"], locked: ["Locked", "muted"],
  solved: ["Solved", "ok"], failed: ["No attempts left", "bad"],
};
const HOMEWORK_STATUS = {
  not_started: ["Not started", "muted"], in_progress: ["In progress", "warn"],
  completed: ["Done", "ok"], overdue: ["Overdue", "bad"],
};
function plural(n, word) { return `${n} ${word}${n === 1 ? "" : "s"}`; }
// ----- graphs (function-plot library in vendor/) -----
function graphBox(expr) {
  return expr ? `<div class="graph" data-fn="${esc(expr)}"></div>` : "";
}

// Draws every <div class="graph"> on the page. Call it after the HTML is on the page.
function drawGraphs() {
  document.querySelectorAll(".graph").forEach(box => {
    const fn = box.dataset.fn.replace(/^\s*y\s*=\s*/, "");   // "y = 2*x" -> "2*x"
    try {
      functionPlot({
        target: box,
        width: Math.min(box.clientWidth || 480, 520),
        height: 280,
        grid: true,
        xAxis: { domain: [-10, 10] },
        yAxis: { domain: [-10, 10] },
        data: [{ fn, color: getComputedStyle(document.body).getPropertyValue("--ink").trim() }],
      });
    } catch {
      box.innerHTML = `<p class="msg error">Can't draw y = ${esc(fn)}</p>`;
    }
  });
}

const LEVEL_NAMES = { easy: "Easy", medium: "Medium", hard: "Hard" };
function level(d) { return `<span class="level ${d}">${LEVEL_NAMES[d] || d}</span>`; }

function bar(done, total) {
  const pct = total ? Math.round(100 * done / total) : 0;
  return `<div class="bar" role="progressbar" aria-valuenow="${pct}" aria-valuemin="0" aria-valuemax="100">
    <span style="width:${pct}%"></span></div>`;
}

function topicCard(t, extra = "") {
  return `<a class="card" href="#/topic/${t.id}">
    <span class="grade">${t.grade}<small>grade</small></span>
    <span class="card-body">
      <span class="card-title">${esc(t.title)}</span>
      ${t.description ? `<span class="meta">${esc(t.description)}</span>` : ""}
      <span class="meta">${plural(t.problem_count, "problem")}</span>
      ${extra}
    </span></a>`;
}

function tag([text, kind]) { return `<span class="tag ${kind}">${text}</span>`; }


// ===================== login state =====================

function logout() {
  localStorage.removeItem("token");
  me = null;
  location.hash = "#/login";
  renderNav();
}

function renderNav() {
  const nav = document.getElementById("nav");
  if (!me) {
    nav.innerHTML = `<a href="#/topics">Topics</a><a href="#/login">Log in</a>`;
    return;
  }
  const mine = me.role === "teacher" ? "My topics" : "My progress";
  nav.innerHTML = `
    <a href="#/topics">Topics</a>
    <a href="#/dashboard">${mine}</a>
    <span class="who">${esc(me.name)}, ${me.role}</span>
    <a href="#/login" onclick="logout(); return false;">Log out</a>`;
}


// ===================== router =====================
// The page part after "#" decides what to show: #/topics, #/topic/2, #/dashboard, #/login

const routes = { login: viewLogin, topics: viewTopics, topic: viewTopic, dashboard: viewDashboard };

async function router() {
  const path = location.hash.replace("#/", "").split("?")[0];   // "topic/2?x=1" -> "topic/2"
  const [name, id] = path.split("/");
  const view = routes[name] || viewTopics;
  renderNav();
  app.innerHTML = `<p class="loading">Loading…</p>`;
  try {
    await view(id);
  } catch (err) {
    app.innerHTML = `<h1>Something went wrong</h1><p class="msg error">${esc(err.message)}</p>`;
  }
}

window.addEventListener("hashchange", router);

async function start() {
  if (localStorage.getItem("token")) {
    try { me = await api("/auth/me"); } catch { me = null; }
  }
  router();
}
start();


// ===================== login / register =====================

function viewLogin() {
  app.innerHTML = `
    <h1>Welcome</h1>
    <p class="lead">Log in to solve problems or to manage your topics.</p>
    <p class="msg error">${esc(flash)}</p>
    <div class="two-cols">
      <form class="panel" onsubmit="onLogin(event)">
        <h2>Log in</h2>
        <label>Email <input name="email" type="email" required autocomplete="email"></label>
        <label>Password <input name="password" type="password" required autocomplete="current-password"></label>
        <div class="actions"><button>Log in</button></div>
        <p id="login-msg" class="msg"></p>
      </form>
      <form class="panel" onsubmit="onRegister(event)">
        <h2>Create an account</h2>
        <label>Name <input name="name" required minlength="2"></label>
        <label>Email <input name="email" type="email" required autocomplete="email"></label>
        <label>Password (8 characters or more)
          <input name="password" type="password" required minlength="8" maxlength="72" autocomplete="new-password"></label>
        <label>I am a
          <select name="role"><option value="student">Student</option><option value="teacher">Teacher</option></select></label>
        <div class="actions"><button>Create account</button></div>
        <p id="register-msg" class="msg"></p>
      </form>
    </div>`;
  flash = "";
}

async function logIn(email, password) {
  const data = await api("/auth/login", { method: "POST", body: JSON.stringify({ email, password }) });
  localStorage.setItem("token", data.access_token);
  me = await api("/auth/me");
  location.hash = "#/dashboard";
}

async function onLogin(event) {
  event.preventDefault();
  const { email, password } = formJSON(event.target);
  try { await logIn(email, password); }
  catch (err) { setMsg("login-msg", err.message, "error"); }
}

async function onRegister(event) {
  event.preventDefault();
  const body = formJSON(event.target);
  try {
    await api("/auth/register", { method: "POST", body: JSON.stringify(body) });
    await logIn(body.email, body.password);        // log in right after registration
  } catch (err) {
    setMsg("register-msg", err.message, "error");
  }
}


// ===================== topics list =====================

async function viewTopics() {
  const grade = new URLSearchParams(location.hash.split("?")[1]).get("grade") || "";
  const topics = await api(`/topics?published=true${grade ? `&grade=${grade}` : ""}`);
  const options = ["", 5, 6, 7, 8, 9, 10, 11].map(g =>
    `<option value="${g}" ${String(g) === grade ? "selected" : ""}>${g ? `Grade ${g}` : "All grades"}</option>`).join("");

  const intro = me ? "" : `
    <section class="intro">
      <p>Solve math problems for grades 5–11 and get the result right away: a hint after a mistake,
        points for a correct answer, and new levels as you go.</p>
      <div class="actions"><a class="button" href="#/login">Log in or create an account</a></div>
    </section>`;

  app.innerHTML = `
    <h1>Topics</h1>
    ${intro}
    <div class="toolbar">
      <p class="lead">Pick a topic, enroll, and solve its problems from easy to hard.</p>
      <label>Grade
        <select onchange="location.hash = this.value ? '#/topics?grade=' + this.value : '#/topics'">${options}</select>
      </label>
    </div>
    <div class="cards">
      ${topics.map(t => topicCard(t)).join("") || `<p class="empty">No published topics yet.</p>`}
    </div>`;
}


// ===================== one topic =====================

async function viewTopic(id) {
  const topic = await api(`/topics/${id}`);
  const isOwner = me && me.id === topic.teacher_id;

  let html = `
    <h1>${esc(topic.title)}</h1>
    <p class="lead">Grade ${topic.grade}${topic.description ? `. ${esc(topic.description)}` : ""}
      ${topic.is_published ? "" : ` ${tag(["Draft", "warn"])}`}</p>`;

  if (isOwner) html += await teacherTopic(topic);
  else if (me && me.role === "student") html += await studentTopic(topic);
  else html += await publicTopic(topic);

  html += await homeworkList(topic.id);
  html += await leaderboard(topic.id);
  app.innerHTML = html;
  drawGraphs();
}

// --- guest or other teacher: read-only list ---
async function publicTopic(topic) {
  const problems = await api(`/topics/${topic.id}/problems`);
  const hint = me ? "" : `<p class="lead"><a href="#/login">Log in as a student</a> to solve these problems.</p>`;
  return `<h2>Problems</h2>${hint}
    <ul class="rows">${problems.map((p, i) => `
      <li><div class="row-head"><span class="num">№ ${i + 1}</span>
        <span>${esc(p.question)}</span>${level(p.difficulty)}<span class="meta">${p.points} points</span></div>
        ${graphBox(p.graph)}</li>`).join("")
      || `<li class="empty">No problems yet.</li>`}</ul>`;
}

// --- student: enroll, then solve ---
async function studentTopic(topic) {
  let problems;
  try {
    problems = await api(`/topics/${topic.id}/my-problems`);
  } catch (err) {
    if (err.status === 403) {                       // not enrolled yet
      return `<h2>Problems</h2>
        <p class="lead">Enroll in this topic to start solving.</p>
        <button onclick="enroll(${topic.id})">Enroll</button>
        <p id="enroll-msg" class="msg"></p>`;
    }
    throw err;
  }

  return `<h2>Your problems</h2>
    <p class="lead">Medium problems open after all easy ones are solved, hard ones after medium.</p>
    <ul class="rows">${problems.map((p, i) => {
      const fresh = lastResult && lastResult.problemId === p.id;
      const result = fresh ? `<p class="msg ${lastResult.kind}">${esc(lastResult.text)}</p>` : "";
      const form = p.status === "available" ? `
        <form class="answer" onsubmit="submitAnswer(event, ${p.id})">
          <input name="answer" required placeholder="Your answer" aria-label="Answer to problem ${i + 1}">
          <button>Check</button>
        </form>` : "";
      const flash = fresh && lastResult.kind === "ok" ? " class=\"just-solved\"" : "";
      return `<li${flash}>
        <div class="row-head"><span class="num">№ ${i + 1}</span>
          <span>${esc(p.question)}</span></div>
        ${p.status === "locked" ? "" : graphBox(p.graph)}
        <div class="row-head meta">
          ${tag(PROBLEM_STATUS[p.status])} ${level(p.difficulty)} <span>${p.points} points</span>
          <span>attempts ${p.attempts_used} of ${p.max_attempts}</span>
          ${p.assignment_id ? `<span>homework</span>` : ""}
        </div>${form}${result}</li>`;
    }).join("") || `<li class="empty">No problems yet.</li>`}</ul>`;
}

async function enroll(topicId) {
  try {
    await api(`/topics/${topicId}/enrollments`, { method: "POST" });
    router();
  } catch (err) { setMsg("enroll-msg", err.message, "error"); }
}

async function submitAnswer(event, problemId) {
  event.preventDefault();
  const { answer } = formJSON(event.target);
  try {
    const r = await api(`/problems/${problemId}/attempts`, { method: "POST", body: JSON.stringify({ answer }) });
    let text = r.message;
    if (r.hint) text += ` Hint: ${r.hint}`;
    if (r.correct_answer) text += ` Correct answer: ${r.correct_answer}`;
    lastResult = { problemId, text, kind: r.is_correct ? "ok" : "error" };
  } catch (err) {
    lastResult = { problemId, text: err.message, kind: "error" };
  }
  await router();                                   // reload the page to show new statuses
}

// --- teacher who owns the topic ---
async function teacherTopic(topic) {
  const [problems, stats, assignments] = await Promise.all([
    api(`/topics/${topic.id}/problems`),
    api(`/topics/${topic.id}/stats`),
    api(`/topics/${topic.id}/assignments`),
  ]);
  const assigned = new Set(assignments.flatMap(a => a.problem_ids));

  const publish = topic.is_published ? "" :
    `<button onclick="publishTopic(${topic.id})">Publish topic</button>`;

  return `
    <div class="actions">${publish}
      <button class="danger" onclick="deleteTopic(${topic.id})">Delete topic</button></div>
    <p id="topic-msg" class="msg"></p>

    <h2>Problems and results</h2>
    <div class="table-wrap"><table>
      <tr><th>№</th><th>Question</th><th>Level</th><th>Tried</th><th>Solved</th><th>Success</th><th></th></tr>
      ${problems.map((p, i) => {
        const s = stats.problems.find(x => x.problem_id === p.id) || {};
        const graph = p.graph ? `<div class="meta">graph: y = ${esc(p.graph)}</div>` : "";
        return `<tr><td>${i + 1}</td><td>${esc(p.question)}${graph}</td><td>${level(p.difficulty)}</td>
          <td>${s.students_tried ?? 0}</td><td>${s.students_solved ?? 0}</td><td>${s.success_rate ?? 0}%</td>
          <td><button class="quiet" onclick="deleteProblem(${p.id})">Delete</button></td></tr>`;
      }).join("") || `<tr><td colspan="7" class="empty">No problems yet. Add the first one below.</td></tr>`}
    </table></div>
    <p class="meta">Students enrolled: ${stats.enrolled_students}</p>

    <h2>Add a problem</h2>
    <form class="panel form-grid" onsubmit="addProblem(event, ${topic.id})">
      <label style="grid-column:1/-1">Question <textarea name="question" required minlength="5"></textarea></label>
      <label>Correct answer <input name="answer" required></label>
      <label>Level <select name="difficulty">
        <option value="easy">Easy</option><option value="medium">Medium</option><option value="hard">Hard</option></select></label>
      <label>Points <input name="points" type="number" min="1" max="100" value="10"></label>
      <label>Attempts <input name="max_attempts" type="number" min="1" max="5" value="3"></label>
      <label style="grid-column:1/-1">Hint (optional) <input name="hint"></label>
      <label style="grid-column:1/-1">Graph (optional): a function of x, for example 2*x - 4 or x^2 - 3
        <input name="graph" placeholder="2*x - 4" oninput="previewGraph(this.value)"></label>
      <div id="graph-preview" style="grid-column:1/-1"></div>
      <div><button>Add problem</button></div>
    </form>
    <p id="problem-msg" class="msg"></p>

    <h2>Give homework</h2>
    <form class="panel" onsubmit="addHomework(event, ${topic.id})">
      <div class="form-grid">
        <label>Title <input name="title" required minlength="3"></label>
        <label>Deadline <input name="due" type="datetime-local" required></label>
      </div>
      <p class="meta">Problems (each problem can be in one homework only):</p>
      <div class="checks">${problems.map((p, i) => `
        <label><input type="checkbox" name="problem" value="${p.id}" ${assigned.has(p.id) ? "disabled" : ""}>
          № ${i + 1}${assigned.has(p.id) ? " (in homework)" : ""}</label>`).join("") || `<span class="empty">Add problems first.</span>`}
      </div>
      <div class="actions"><button>Give homework</button></div>
      <p id="homework-msg" class="msg"></p>
    </form>`;
}

// live preview while the teacher types the function
function previewGraph(expr) {
  const box = document.getElementById("graph-preview");
  box.innerHTML = graphBox(expr.trim());
  drawGraphs();
}

async function publishTopic(id) {
  try { await api(`/topics/${id}/publish`, { method: "POST" }); router(); }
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
  try { await api(`/topics/${topicId}/problems`, { method: "POST", body: JSON.stringify(body) }); router(); }
  catch (err) { setMsg("problem-msg", err.message, "error"); }
}

async function deleteProblem(id) {
  if (!confirm("Delete this problem?")) return;
  try { await api(`/problems/${id}`, { method: "DELETE" }); router(); }
  catch (err) { setMsg("topic-msg", err.message, "error"); }
}

async function addHomework(event, topicId) {
  event.preventDefault();
  const form = new FormData(event.target);
  const body = {
    title: form.get("title"),
    due_at: new Date(form.get("due")).toISOString(),   // local time -> UTC for the server
    problem_ids: form.getAll("problem").map(Number),
  };
  if (body.problem_ids.length === 0) return setMsg("homework-msg", "Choose at least one problem.", "error");
  try { await api(`/topics/${topicId}/assignments`, { method: "POST", body: JSON.stringify(body) }); router(); }
  catch (err) { setMsg("homework-msg", err.message, "error"); }
}

// --- parts shown to everyone ---
async function homeworkList(topicId) {
  const list = await api(`/topics/${topicId}/assignments`);
  if (list.length === 0) return "";
  const canReport = me && me.role === "teacher";
  return `<h2>Homework</h2><ul class="rows">${list.map(a => `
    <li><div class="row-head"><span class="row-title">${esc(a.title)}</span>
      <span class="meta">due ${fmtDate(a.due_at)}, ${plural(a.problem_ids.length, "problem")}</span>
      ${canReport ? `<button class="quiet" onclick="showReport(${a.id})">Show report</button>` : ""}</div>
      <div id="report-${a.id}"></div></li>`).join("")}</ul>`;
}

async function showReport(assignmentId) {
  const box = document.getElementById(`report-${assignmentId}`);
  try {
    const r = await api(`/assignments/${assignmentId}/report`);
    box.innerHTML = `<div class="table-wrap"><table>
      <tr><th>Student</th><th>Status</th><th>Solved</th></tr>
      ${r.students.map(s => `<tr><td>${esc(s.name)}</td><td>${tag(HOMEWORK_STATUS[s.status])}</td>
        <td>${s.solved} of ${s.total}</td></tr>`).join("") || `<tr><td colspan="3" class="empty">No students enrolled.</td></tr>`}
    </table></div>`;
  } catch (err) {
    box.innerHTML = `<p class="msg error">${esc(err.message)}</p>`;
  }
}

async function leaderboard(topicId) {
  const rows = await api(`/topics/${topicId}/leaderboard`);
  if (rows.length === 0) return "";
  return `<h2>Leaderboard</h2><div class="table-wrap"><table>
    <tr><th>Place</th><th>Student</th><th>Points</th><th>Solved</th></tr>
    ${rows.map(r => `<tr${r.rank <= 3 ? ` class="top top-${r.rank}"` : ""}><td><span class="place">${r.rank}</span></td><td>${esc(r.name)}</td><td>${r.score}</td><td>${r.solved}</td></tr>`).join("")}
  </table></div>`;
}


// ===================== dashboard =====================

async function viewDashboard() {
  if (!me) { location.hash = "#/login"; return; }
  if (me.role === "teacher") return teacherDashboard();
  return studentDashboard();
}

async function studentDashboard() {
  const [progress, homework] = await Promise.all([
    api(`/users/${me.id}/progress`),
    api(`/users/${me.id}/assignments`),
  ]);
  app.innerHTML = `
    <h1>My progress</h1>
    <p class="lead">Total points: ${progress.total_score}</p>

    <h2>Homework</h2>
    <ul class="rows">${homework.map(h => `
      <li><div class="row-head">
        <a class="row-title" href="#/topic/${h.topic_id}">${esc(h.title)}</a>
        ${tag(HOMEWORK_STATUS[h.status])}
        <span class="meta">due ${fmtDate(h.due_at)}, solved ${h.solved} of ${h.total}</span>
      </div>${bar(h.solved, h.total)}</li>`).join("") || `<li class="empty">No homework yet.</li>`}
    </ul>

    <h2>My topics</h2>
    <ul class="rows">${progress.topics.map(t => `
      <li><div class="row-head">
        <a class="row-title" href="#/topic/${t.topic_id}">${esc(t.title)}</a>
        <span class="meta">solved ${t.solved} of ${t.total_problems}, ${t.score} of ${t.max_score} points</span>
      </div>${bar(t.solved, t.total_problems)}</li>`).join("")
      || `<li class="empty">You haven't enrolled yet. <a href="#/topics">Choose a topic</a>.</li>`}
    </ul>`;
}

async function teacherDashboard() {
  const topics = (await api("/topics")).filter(t => t.teacher_id === me.id);
  app.innerHTML = `
    <h1>My topics</h1>
    <p class="lead">Create a topic, add problems, then publish it so students can enroll.</p>
    <div class="cards">
      ${topics.map(t => topicCard(t, t.is_published ? tag(["Published", "ok"]) : tag(["Draft", "warn"]))).join("")
        || `<p class="empty">No topics yet. Create your first one below.</p>`}
    </div>

    <h2>Create a topic</h2>
    <form class="panel form-grid" onsubmit="createTopic(event)">
      <label>Title <input name="title" required minlength="3"></label>
      <label>Grade <select name="grade">${[5, 6, 7, 8, 9, 10, 11].map(g => `<option>${g}</option>`).join("")}</select></label>
      <label style="grid-column:1/-1">Description (optional) <input name="description"></label>
      <div><button>Create topic</button></div>
    </form>
    <p id="create-msg" class="msg"></p>`;
}

async function createTopic(event) {
  event.preventDefault();
  const body = formJSON(event.target);
  body.grade = Number(body.grade);
  if (!body.description) delete body.description;
  try {
    const topic = await api("/topics", { method: "POST", body: JSON.stringify(body) });
    location.hash = `#/topic/${topic.id}`;
  } catch (err) { setMsg("create-msg", err.message, "error"); }
}