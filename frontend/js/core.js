// Shared state, the API helper, small HTML helpers and the top navigation.

const app = document.getElementById("app");
let me = null;          // the logged-in user (from GET /auth/me), or null
let flash = "";         // a message to show on the next page (e.g. "session expired")
let lastResult = null;  // result of the last answer, shown under that problem


// ===================== talking to the backend =====================

// One function for every request: adds the JWT token, turns errors into readable messages.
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

function post(path, body) {
  return api(path, { method: "POST", body: body === undefined ? undefined : JSON.stringify(body) });
}


// ===================== small HTML helpers =====================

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

function plural(n, word) { return `${n} ${word}${n === 1 ? "" : "s"}`; }

const PROBLEM_STATUS = {
  available: ["To solve", "muted"], locked: ["Locked", "muted"],
  solved: ["Solved", "ok"], failed: ["No attempts left", "bad"],
};
const HOMEWORK_STATUS = {
  not_started: ["Not started", "muted"], in_progress: ["In progress", "warn"],
  completed: ["Done", "ok"], overdue: ["Overdue", "bad"],
};
function tag([text, kind]) { return `<span class="tag ${kind}">${text}</span>`; }

const LEVEL_NAMES = { easy: "Easy", medium: "Medium", hard: "Hard" };
function level(d) { return `<span class="level ${d}">${LEVEL_NAMES[d] || d}</span>`; }

function bar(done, total) {
  const pct = total ? Math.round(100 * done / total) : 0;
  return `<div class="bar" role="progressbar" aria-valuenow="${pct}" aria-valuemin="0" aria-valuemax="100">
    <span style="width:${pct}%"></span></div>`;
}

// a progress "slider": a track with a round thumb that shows the percent
function slider(percent, label = "") {
  const p = Math.max(0, Math.min(100, Math.round(percent || 0)));
  const left = Math.min(Math.max(p, 4), 96);              // keep the thumb inside the track
  return `<div class="slider" role="progressbar" aria-valuenow="${p}" aria-valuemin="0" aria-valuemax="100"
      aria-label="${esc(label || "Progress")}">
    <div class="slider-track"><div class="slider-fill" style="width:${p}%"></div>
      <div class="slider-thumb" style="left:${left}%">${p}%</div></div>
    ${label ? `<div class="slider-scale"><span>${esc(label)}</span><span>100%</span></div>` : ""}
  </div>`;
}

// a small round progress indicator
function ring(percent) {
  const p = Math.round(percent || 0);
  return `<span class="ring" style="--p:${p}" role="img" aria-label="${p}% done"><span>${p}%</span></span>`;
}

// a date as a little calendar chip
function dateChip(value, kind = "") {
  const d = new Date(value);
  return `<span class="date-chip ${kind}"><b>${d.getDate()}</b>
    <span>${d.toLocaleDateString([], { month: "short" })}</span></span>`;
}

function timeLeft(value) {
  const hours = (new Date(value) - Date.now()) / 36e5;
  if (hours < 0) return "deadline passed";
  if (hours < 24) return `${Math.max(1, Math.round(hours))} h left`;
  return `${plural(Math.round(hours / 24), "day")} left`;
}

function topicCard(t, extra = "") {
  const lessons = t.lesson_count ? `${plural(t.lesson_count, "lesson")}, ` : "";
  return `<a class="card g${t.grade}" href="#/topic/${t.id}">
    <span class="grade">${t.grade}<small>grade</small></span>
    <span class="card-body">
      <span class="card-title">${esc(t.title)}</span>
      ${t.description ? `<span class="meta">${esc(t.description)}</span>` : ""}
      <span class="meta">${lessons}${plural(t.problem_count, "problem")}</span>
      ${extra}
    </span></a>`;
}


// ===================== login state and navigation =====================

function logout() {
  localStorage.removeItem("token");
  me = null;
  location.hash = "#/login";
  renderNav();
}

function renderNav() {
  const nav = document.getElementById("nav");
  const page = location.hash.replace("#/", "").split(/[/?]/)[0] || "home";
  const link = (href, text, names, extra = "") =>
    `<a href="#/${href}" ${names.includes(page) ? 'aria-current="page"' : ""} ${extra}>${text}</a>`;
  if (!me) {
    nav.innerHTML = link("", "Courses", ["home", "grade", "topic", "topics"]) +
      link("login", "Log in", ["login"], 'class="nav-cta"');
    return;
  }
  const links = me.role === "teacher"
    ? link("dashboard", "My topics", ["dashboard"]) + link("classes", "Classes", ["classes", "class"])
    : link("dashboard", "My learning", ["dashboard"]) + link("classes", "My class", ["classes", "class"]) +
      link("mistakes", "Mistakes", ["mistakes"]);
  nav.innerHTML = `
    ${link("", "Courses", ["home", "grade", "topic", "topics"])}
    ${links}
    <span class="who"><span class="avatar" aria-hidden="true">${esc(me.name.trim()[0] || "?")}</span>
      ${esc(me.name)}</span>
    <a href="#/login" onclick="logout(); return false;">Log out</a>`;
}
