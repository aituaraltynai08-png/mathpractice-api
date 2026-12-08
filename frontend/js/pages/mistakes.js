// Work on mistakes: every problem with a wrong answer, and practice for finished ones (no points).

async function viewMistakes() {
  if (!me) { location.hash = "#/login"; return; }
  const mistakes = await api(`/users/${me.id}/mistakes`);
  const STATUS = { available: ["Still open", "warn"], failed: ["No attempts left", "bad"], solved: ["Solved later", "ok"] };

  app.innerHTML = `
    <h1>Mistakes</h1>
    <p class="lead">Problems where you gave a wrong answer. Open ones still count for points;
      for finished ones you can practise again (practice gives no points).</p>
    <div class="box"><ul class="rows">${mistakes.map(m => `
      <li>
        <div class="row-head">${tag(STATUS[m.status])} ${level(m.difficulty)}
          <a class="meta" href="#/topic/${m.topic_id}/homework">${esc(m.topic_title)}</a></div>
        <p class="question">${esc(m.question)}</p>
        ${graphBox(m.graph)}
        <p class="meta">Your wrong answers: ${m.wrong_answers.map(a => `<s>${esc(a)}</s>`).join(", ")}</p>
        ${m.hint ? `<p class="meta">Hint: ${esc(m.hint)}</p>` : ""}
        ${m.correct_answer !== null ? `<p class="meta">Correct answer: <b>${esc(m.correct_answer)}</b></p>` : ""}
        ${m.status === "available"
          ? `<a class="button" href="#/topic/${m.topic_id}/homework">Try again for points</a>`
          : `<form class="answer" onsubmit="practiceAnswer(event, ${m.problem_id})">
              <input name="answer" required placeholder="Practice answer" aria-label="Practice answer">
              <button class="quiet">Check</button></form>
            <p id="practice-${m.problem_id}" class="msg"></p>`}
      </li>`).join("") || `<li class="empty">No mistakes yet. Keep going!</li>`}
    </ul></div>`;
  drawGraphs();
}

async function practiceAnswer(event, problemId) {
  event.preventDefault();
  const { answer } = formJSON(event.target);
  try {
    const r = await post(`/problems/${problemId}/practice`, { answer });
    setMsg(`practice-${problemId}`, r.message, r.is_correct ? "ok" : "error");
  } catch (err) { setMsg(`practice-${problemId}`, err.message, "error"); }
}
