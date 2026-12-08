// Math content: function graphs, theory with formulas, YouTube lessons and the activity chart.


// ===================== graphs (function-plot library in vendor/) =====================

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

// live preview while the teacher types the function
function previewGraph(expr) {
  const box = document.getElementById("graph-preview");
  box.innerHTML = graphBox(expr.trim());
  drawGraphs();
}


// ===================== theory: simple text with formulas (KaTeX in vendor/) =====================
// Supported:  ## heading,  - list item,  **bold**,  $inline formula$,  $$big formula$$ on its own line.

function tex(source, display) {
  if (!window.katex) return `<code>${esc(source)}</code>`;
  // KaTeX builds safe HTML itself; throwOnError: false shows a red formula instead of crashing
  return katex.renderToString(source, { displayMode: display, throwOnError: false });
}

// one line of text: formulas between $...$, everything else escaped, **bold** allowed
function inlineText(line) {
  return line.split(/(\$[^$]+\$)/).map(part => {
    if (part.length > 2 && part.startsWith("$") && part.endsWith("$")) return tex(part.slice(1, -1), false);
    return esc(part).replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
  }).join("");
}

function renderTheory(text) {
  let html = "";
  let paragraph = [];
  let list = [];
  const flush = () => {
    if (paragraph.length) html += `<p>${paragraph.join(" ")}</p>`;
    if (list.length) html += `<ul>${list.map(item => `<li>${item}</li>`).join("")}</ul>`;
    paragraph = [];
    list = [];
  };

  for (const raw of (text || "").split(/\r?\n/)) {
    const line = raw.trim();
    const block = line.match(/^\$\$(.+)\$\$$/);
    if (!line) flush();
    else if (line.startsWith("#")) { flush(); html += `<h3>${inlineText(line.replace(/^#+\s*/, ""))}</h3>`; }
    else if (block) { flush(); html += `<div class="math-block">${tex(block[1], true)}</div>`; }
    else if (/^[-*]\s+/.test(line)) { if (paragraph.length) flush(); list.push(inlineText(line.replace(/^[-*]\s+/, ""))); }
    else { if (list.length) flush(); paragraph.push(inlineText(line)); }
  }
  flush();
  return html;
}


// ===================== video lessons =====================
// Shows a thumbnail first; the real YouTube player loads only after a click (faster page).

function videoPlayer(lesson, topic) {
  if (lesson.video_id) {
    return `<div class="player">
      <button class="video-play" onclick="playVideo(this, '${esc(lesson.video_id)}')" aria-label="Play: ${esc(lesson.title)}">
        <img src="https://i.ytimg.com/vi/${esc(lesson.video_id)}/hqdefault.jpg" alt="" loading="lazy">
        <span class="play-icon" aria-hidden="true"></span>
      </button></div>`;
  }
  // no video yet: offer a YouTube search for this lesson
  const query = encodeURIComponent(`${lesson.title} ${topic.title} math grade ${topic.grade}`);
  return `<div class="player no-video">
    <div><b>The video for this lesson is coming soon</b>
      <p>Read the key terms and the notes below, or watch a lesson on YouTube.</p></div>
    <a class="button light small" href="https://www.youtube.com/results?search_query=${query}" target="_blank"
      rel="noopener">Find a video on YouTube</a>
  </div>`;
}

function playVideo(button, videoId) {
  button.outerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${videoId}?autoplay=1&rel=0"
    title="Video lesson" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>`;
}

// "Term — definition" lines -> small cards
function termCards(text) {
  const items = (text || "").split(/\r?\n/).map(line => line.trim()).filter(Boolean).map(line => {
    const [term, ...rest] = line.split(/\s+[—–-]\s+/);
    return `<div class="term"><b>${inlineText(term)}</b>${rest.length ? `<span>${inlineText(rest.join(" — "))}</span>` : ""}</div>`;
  });
  return items.length ? `<div class="terms">${items.join("")}</div>` : `<p class="empty">No key terms yet.</p>`;
}


// ===================== activity chart (plain SVG) =====================
// One bar per day: correct answers at the bottom, wrong answers on top.

function activityChart(days) {
  const W = 680, H = 190, left = 30, bottom = 26, top = 8;
  const plotH = H - bottom - top;
  const max = Math.max(4, ...days.map(d => d.attempts));
  const tickTop = Math.ceil(max / 2) * 2;                    // an even number, so the middle tick is whole
  const y = v => top + plotH - (v / tickTop) * plotH;
  const slot = (W - left) / days.length;
  const barW = Math.max(6, slot - 10);
  const short = d => new Date(d + "T00:00:00").toLocaleDateString([], { day: "numeric", month: "short" });

  let grid = "";
  for (const v of [0, tickTop / 2, tickTop]) {
    grid += `<line x1="${left}" x2="${W}" y1="${y(v)}" y2="${y(v)}" class="chart-grid"/>
      <text x="${left - 6}" y="${y(v) + 4}" class="chart-axis" text-anchor="end">${v}</text>`;
  }

  let bars = "";
  days.forEach((d, i) => {
    const x = left + i * slot + (slot - barW) / 2;
    const wrong = d.attempts - d.solved;
    const okTop = y(d.solved);
    let marks = "";
    if (d.solved) marks += `<rect x="${x}" y="${okTop}" width="${barW}" height="${y(0) - okTop}" rx="3" class="chart-ok"/>`;
    if (wrong) {
      const wTop = y(d.attempts);
      const gap = d.solved ? 2 : 0;                           // a thin gap between the two parts
      marks += `<rect x="${x}" y="${wTop}" width="${barW}" height="${Math.max(okTop - wTop - gap, 1)}" rx="3" class="chart-wrong"/>`;
    }
    const label = i % 2 === days.length % 2 ? "" :
      `<text x="${x + barW / 2}" y="${H - 8}" class="chart-axis" text-anchor="middle">${short(d.day)}</text>`;
    bars += `<g class="chart-day">
      <title>${short(d.day)}: ${d.solved} correct, ${wrong} wrong</title>
      <rect x="${left + i * slot}" y="${top}" width="${slot}" height="${plotH}" class="chart-hit"/>
      ${marks}${label}</g>`;
  });

  const total = days.reduce((s, d) => s + d.attempts, 0);
  const table = days.map(d => `<tr><td>${short(d.day)}</td><td>${d.solved}</td><td>${d.attempts - d.solved}</td></tr>`).join("");
  return `<div class="chart">
    <div class="legend"><span><i class="swatch chart-ok"></i>Correct</span><span><i class="swatch chart-wrong"></i>Wrong</span></div>
    <svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Answers per day for the last ${days.length} days: ${total} in total">
      ${grid}${bars}
    </svg>
    <details><summary>Show as a table</summary>
      <div class="table-wrap"><table><tr><th>Day</th><th>Correct</th><th>Wrong</th></tr>${table}</table></div>
    </details>
  </div>`;
}
