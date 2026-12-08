const state = { catalog: null, language: "java", group: "", topics: [], index: 0 };

const byId = (id) => document.getElementById(id);
const escapeHtml = value => String(value ?? "").replace(/[&<>"']/g, char =>
  ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[char])
);

async function request(path, options = {}) {
  const response = await fetch(path, options);
  if (!response.ok) throw new Error((await response.text()) || response.statusText);
  return response.json();
}

function toast(message) {
  const node = byId("toast");
  node.textContent = message;
  node.classList.add("show");
  setTimeout(() => node.classList.remove("show"), 1800);
}

function renderTopics() {
  const query = byId("search").value.trim().toLowerCase();
  state.topics = state.catalog.filter(item =>
    item.language === state.language &&
    (state.group === "__all__" || item.group === state.group) &&
    (!query || `${item.title} ${item.summary} ${item.group} ${item.introduced}`.toLowerCase().includes(query))
  );
  const list = byId("topics");
  list.replaceChildren(...state.topics.map((topic, index) => {
    const button = document.createElement("button");
    button.className = `topic ${index === state.index ? "active" : ""}`;
    button.textContent = topic.title;
    button.onclick = () => { state.index = index; renderLesson(); renderTopics(); };
    return button;
  }));
  byId("progress").textContent = `${state.topics.length} topics in this view`;
  state.index = Math.min(state.index, Math.max(0, state.topics.length - 1));
  renderLesson();
}

function renderLesson() {
  const topic = state.topics[state.index];
  if (!topic) {
    byId("title").textContent = "No matching topic";
    byId("code").textContent = "";
    return;
  }
  byId("level").textContent = topic.level;
  byId("version").textContent = topic.introduced;
  byId("track").textContent = topic.group;
  byId("title").textContent = topic.title;
  byId("summary").textContent = topic.summary;
  byId("purpose").textContent = topic.purpose;
  byId("uses").replaceChildren(...topic.useCases.map(text => {
    const li = document.createElement("li"); li.textContent = text; return li;
  }));
  byId("cautions").replaceChildren(...topic.cautions.map(text => {
    const li = document.createElement("li"); li.textContent = text; return li;
  }));
  byId("commands").textContent = topic.processCommands.length
    ? topic.processCommands.map(command => `$ ${command}`).join("\n")
    : "This topic has no process-level command switches. Select a Process-Level Flags topic.";
  byId("copy-commands").disabled = !topic.processCommands.length;
  byId("code").textContent = topic.example;
  byId("previous").disabled = state.index === 0;
  byId("next").disabled = state.index >= state.topics.length - 1;
  byId("run-status").textContent = "";
  byId("output").textContent = "Select Run to execute this catalog example.";
}

function updateGroups() {
  const groups = [...new Set(state.catalog.filter(item => item.language === state.language).map(item => item.group))];
  const select = byId("group");
  select.replaceChildren(...[["__all__", "All groups"], ...groups.map(group => [group, group])].map(([value, label]) => {
    const option = document.createElement("option");
    option.value = value;
    option.textContent = label;
    return option;
  }));
  state.group = "__all__";
  state.index = 0;
}

async function start() {
  state.catalog = await request("/api/catalog");
  updateGroups();
  renderTopics();
}

byId("language").onchange = event => {
  state.language = event.target.value;
  state.index = 0;
  updateGroups();
  renderTopics();
};
byId("group").onchange = event => { state.group = event.target.value; state.index = 0; renderTopics(); };
byId("search").oninput = () => { state.index = 0; renderTopics(); };
byId("previous").onclick = () => { if (state.index > 0) { state.index--; renderLesson(); renderTopics(); } };
byId("next").onclick = () => { if (state.index < state.topics.length - 1) { state.index++; renderLesson(); renderTopics(); } };
byId("copy").onclick = async () => {
  const topic = state.topics[state.index];
  if (!topic) return;
  await navigator.clipboard.writeText(topic.example);
  toast("Code copied");
};
byId("copy-commands").onclick = async () => {
  const topic = state.topics[state.index];
  if (!topic || !topic.processCommands.length) return;
  await navigator.clipboard.writeText(topic.processCommands.join("\n"));
  toast("Process commands copied");
};
byId("inspect").onclick = async () => {
  const topic = state.topics[state.index];
  if (!topic) return;
  byId("run-status").textContent = "Inspecting installed runtime…";
  byId("inspect").disabled = true;
  try {
    const result = await request("/api/inspect-flags", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({language: topic.language})
    });
    const sections = result.sections.map(section =>
      `$ ${section.command}\n${section.output || `(exit ${section.exitCode})`}`
    );
    byId("output").textContent = sections.join("\n\n") || result.error || "No option output.";
    byId("run-status").textContent = result.ok ? "Inspection complete" : "Inspection unavailable";
  } catch (error) {
    byId("run-status").textContent = "Inspection failed";
    byId("output").textContent = error.message;
  } finally {
    byId("inspect").disabled = false;
  }
};
byId("run").onclick = async () => {
  const topic = state.topics[state.index];
  if (!topic) return;
  byId("run").disabled = true;
  byId("run-status").textContent = "Running…";
  try {
    const result = await request("/api/run", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({language: topic.language, id: topic.id})
    });
    byId("run-status").textContent = result.ok ? "Passed" : "Needs attention";
    byId("output").textContent = result.stdout + (result.stderr ? `\n${result.stderr}` : "");
  } catch (error) {
    byId("run-status").textContent = "Failed";
    byId("output").textContent = error.message;
  } finally {
    byId("run").disabled = false;
  }
};
byId("quit").onclick = async () => {
  try { await request("/api/quit", {method: "POST"}); } catch (_) {}
  document.body.innerHTML = "<main style='display:block;padding:10vh;text-align:center'><h1>Academy closed</h1><p>You can close this tab.</p></main>";
};
byId("latest-close").onclick = () => byId("latest-dialog").close();
byId("latest").onclick = async () => {
  const dialog = byId("latest-dialog");
  byId("latest-summary").textContent = "Checking a bounded set of official sources…";
  byId("latest-results").replaceChildren();
  dialog.showModal();
  try {
    const result = await request("/api/latest");
    byId("latest-summary").textContent =
      `${result.label} — checked ${result.checked_at}. No release or feature claim is inferred from a failed check.`;
    byId("latest-results").innerHTML = result.updates.map(item => `
      <article class="latest-item">
        <h3>${escapeHtml(item.title)} · ${escapeHtml(item.status)}</h3>
        <p><strong>What changed:</strong> ${escapeHtml(item.what_changed)}</p>
        <p><strong>Why it matters:</strong> ${escapeHtml(item.why)}</p>
        <p><strong>Learn next:</strong> ${escapeHtml(item.learn_next)}</p>
        <p><a href="${escapeHtml(item.url)}" target="_blank" rel="noreferrer">${escapeHtml(item.url)}</a></p>
      </article>
    `).join("");
  } catch (error) {
    byId("latest-summary").textContent = `Latest updates unavailable: ${error.message}`;
  }
};

start().catch(error => toast(error.message));
