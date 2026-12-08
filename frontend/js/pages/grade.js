// One grade: what is studied and the list of its topics (with progress for a student).

async function viewGrade(grade) {
  grade = Number(grade);
  if (!(grade >= 5 && grade <= 11)) { location.hash = "#/"; return; }
  const requests = [api("/topics/grades"), api(`/topics?grade=${grade}&published=true`)];
  if (me && me.role === "student") requests.push(api(`/users/${me.id}/topic-progress?grade=${grade}`));
  const [grades, topics, progress = []] = await Promise.all(requests);
  const info = grades.find(g => g.grade === grade);
  const byTopic = Object.fromEntries(progress.map(p => [p.topic_id, p]));
  const overall = progress.length ? progress.reduce((s, p) => s + p.percent, 0) / progress.length : null;

  app.innerHTML = `
    <nav class="grade-switch" aria-label="Grades">${[5, 6, 7, 8, 9, 10, 11].map(g =>
      `<a href="#/grade/${g}" ${g === grade ? 'aria-current="page"' : ""}>Grade ${g}</a>`).join("")}</nav>
    <section class="grade-banner g${grade}">
      <span class="grade-num">${grade}</span>
      <div><h1>Grade ${grade} math</h1><p>${esc(info ? info.about : "")}</p>
        <p class="meta">${plural(topics.length, "topic")}, each with lessons, mini tests and homework.</p></div>
    </section>
    ${overall !== null ? `<div class="box"><h3>Your progress in grade ${grade}</h3>${slider(overall)}</div>` : ""}
    <h2>Topics</h2>
    <div class="units">${topics.map((t, i) => unitRow(t, i + 1, byTopic[t.id])).join("")
      || `<p class="empty">No topics in this grade yet.</p>`}</div>`;
}

function unitRow(t, number, progress) {
  const side = progress
    ? `${ring(progress.percent)}<span class="meta">${progress.lessons_passed}/${progress.lessons_total} lessons</span>`
    : `<span class="meta">${plural(t.lesson_count, "lesson")}</span><span class="meta">${plural(t.problem_count, "problem")}</span>`;
  return `<a class="unit g${t.grade}" href="#/topic/${t.id}">
    <span class="unit-num">${number}</span>
    <span><span class="unit-title">${esc(t.title)}</span><br><span class="unit-desc">${esc(t.description || "")}</span></span>
    <span class="unit-side">${side}</span>
  </a>`;
}
