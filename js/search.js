// Client-side replacement for Textpattern's search, using the /search.json index made at build time
(async function () {
  const query = (new URLSearchParams(location.search).get("q") || "").trim();
  if (!query) return;

  document.getElementById("query").value = query;
  const status = document.getElementById("search-heading");
  status.textContent = "Searching...";
  let posts;
  try {
    const response = await fetch("/search.json");
    if (!response.ok) throw new Error(response.statusText);
    posts = await response.json();
  } catch {
    status.textContent = "Search is unavailable. Try again or browse History by year.";
    return;
  }
  const words = query.toLowerCase().split(/\s+/);
  const found = posts.filter((post) => {
    const haystack = `${post.title} ${post.text}`.toLowerCase();
    return words.every((word) => haystack.includes(word));
  });

  status.textContent = found.length
    ? `${found.length} ${found.length === 1 ? "article" : "articles"} found for “${query}”`
    : `No results for “${query}”. Try fewer words or check the spelling.`;
  for (const post of found) {
    const item = document.createElement("li");
    const title = item.appendChild(document.createElement("h2"));
    const link = title.appendChild(document.createElement("a"));
    link.href = post.url;
    link.textContent = post.title;
    const date = item.appendChild(document.createElement("p"));
    date.className = "meta";
    date.textContent = post.date;
    const text = post.text.toLowerCase();
    const match = words.find((word) => text.includes(word));
    const start = match ? Math.max(0, text.indexOf(match) - 65) : 0;
    item.appendChild(document.createElement("p")).textContent =
      (start ? "..." : "") + post.text.slice(start, start + 185) + (post.text.length > start + 185 ? "..." : "");
    document.getElementById("article-list").append(item);
  }
})();
