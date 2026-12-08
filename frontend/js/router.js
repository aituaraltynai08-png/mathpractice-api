// The part after "#" decides what to show:
// #/ (home), #/grade/7, #/topic/2, #/topic/2/3 (lesson 3), #/topic/2/homework,
// #/dashboard, #/classes, #/class/1, #/mistakes, #/topics?search=..., #/login
// This file is loaded last, so every page function already exists.

let keepScroll = false;   // true = re-draw the page but stay at the same place (after an answer)

const routes = {
  "": viewHome, login: viewLogin, grade: viewGrade, topics: viewTopics, topic: viewTopic,
  dashboard: viewDashboard, classes: viewClasses, class: viewClass, mistakes: viewMistakes,
};

async function router() {
  const path = location.hash.replace(/^#\/?/, "").split("?")[0];   // "topic/2/3?x=1" -> "topic/2/3"
  const [name, id, step] = path.split("/");
  const view = routes[name] || viewHome;
  const y = window.scrollY;
  renderNav();
  if (!keepScroll) app.innerHTML = `<p class="loading">Loading…</p>`;
  try {
    await view(id, step);
  } catch (err) {
    app.innerHTML = `<h1>Something went wrong</h1><p class="msg error">${esc(err.message)}</p>
      <p><a href="#/">Back to courses</a></p>`;
  }
  window.scrollTo(0, keepScroll ? y : 0);
  keepScroll = false;
}

window.addEventListener("hashchange", () => {
  quizShown = null;     // a new page starts with a clean test
  lastResult = null;
  router();
});

async function start() {
  if (localStorage.getItem("token")) {
    try { me = await api("/auth/me"); } catch { me = null; }
  }
  router();
}
start();
