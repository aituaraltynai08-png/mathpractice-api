// Home page: what MathPractice is, and the seven grades to choose from.

async function viewHome() {
  const grades = await api("/topics/grades");
  const totalTopics = grades.reduce((sum, g) => sum + g.topic_count, 0);
  const start = me
    ? `<a class="button light big" href="#/dashboard">Continue learning</a>`
    : `<a class="button light big" href="#/login">Start learning — it's free</a>
       <a class="button ghost big" href="#/grade/7">Look inside</a>`;
  const symbols = ["π", "√x", "x²", "∑", "Δ", "∫", "≈", "%", "sin α", "a/b"];

  app.innerHTML = `
    <section class="hero">
      <div class="hero-math" aria-hidden="true">${symbols.map((s, i) =>
        `<span style="left:${58 + (i * 37) % 38}%; top:${8 + (i * 29) % 80}%">${s}</span>`).join("")}</div>
      <h1>Math for grades 5–11, one lesson at a time</h1>
      <p>Pick your grade, watch a short video, read the notes, pass a mini test and do your homework.
        Your teacher sees your progress in your class.</p>
      <div class="actions">${start}</div>
      <div class="hero-stats">
        <div><b>7</b>grades</div><div><b>${totalTopics}</b>topics</div>
        <div><b>3</b>levels of problems</div>
      </div>
    </section>

    <div class="section-head"><h2>Choose your grade</h2>
      <form class="search" onsubmit="searchFromHome(event)" role="search">
        <input name="q" placeholder="Search a topic, e.g. fractions" aria-label="Search topics">
        <button class="quiet">Search</button>
      </form></div>
    <div class="grades">${grades.map(gradeTile).join("")}</div>

    <h2>How it works</h2>
    <div class="steps">
      ${[["Watch", "Every topic is split into short lessons with a video and key terms."],
         ["Read the notes", "A short summary of the lesson with formulas, to repeat before a test."],
         ["Pass the mini test", "3 quick questions after each lesson show if you got it."],
         ["Do the homework", "Problems from easy to hard, with hints and deadlines from your teacher."]]
        .map(([title, text], i) => `<div class="step-card"><span class="step-num">${i + 1}</span>
          <h3>${title}</h3><p>${text}</p></div>`).join("")}
    </div>`;
}

function gradeTile(g) {
  return `<a class="grade-tile g${g.grade}" href="#/grade/${g.grade}">
    <span class="grade-num">${g.grade}</span>
    <h3>Grade ${g.grade}</h3>
    <p>${esc(g.about)}</p>
    <span class="go">${plural(g.topic_count, "topic")} →</span>
  </a>`;
}

function searchFromHome(event) {
  event.preventDefault();
  const q = formJSON(event.target).q.trim();
  if (q) location.hash = `#/topics?search=${encodeURIComponent(q)}`;
}
