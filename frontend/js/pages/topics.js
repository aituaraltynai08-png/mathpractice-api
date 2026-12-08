// Search results: topics of every grade whose title matches.

async function viewTopics() {
  const params = new URLSearchParams(location.hash.split("?")[1]);
  const search = params.get("search") || "";
  const query = new URLSearchParams({ published: "true" });
  if (search) query.set("search", search);
  const topics = await api(`/topics?${query}`);
  app.innerHTML = `
    <p class="crumbs"><a href="#/">Courses</a><span aria-hidden="true">›</span><span>Search</span></p>
    <h1>${search ? `Topics for “${esc(search)}”` : "All topics"}</h1>
    <form class="search" onsubmit="searchFromHome(event)" role="search" style="margin:14px 0 22px">
      <input name="q" value="${esc(search)}" placeholder="Search a topic" aria-label="Search topics">
      <button class="quiet">Search</button>
    </form>
    <div class="cards">${topics.map(t => topicCard(t)).join("") || `<p class="empty">Nothing found. Try another word.</p>`}</div>`;
}
