const STORAGE_TOKEN_KEY = "lc_github_token";
const STORAGE_PIN_KEY = "lc_dashboard_pin";

let state = null;
let currentFilter = "all";

const $ = (id) => document.getElementById(id);

function authHeaders() {
  const headers = { "Content-Type": "application/json" };
  const tok = localStorage.getItem(STORAGE_TOKEN_KEY);
  const pin = localStorage.getItem(STORAGE_PIN_KEY);
  if (tok) headers["X-GitHub-Token"] = tok;
  if (pin) headers["X-Submit-Pin"] = pin;
  return headers;
}

async function fetchStatus() {
  $("refreshBtn").disabled = true;
  $("refreshBtn").textContent = "Syncing…";
  try {
    const res = await fetch(`/api/status?ts=${Date.now()}`, { headers: authHeaders(), cache: "no-store" });
    const data = await res.json();
    if (!res.ok || !data.ok) throw new Error(data.error || "Failed to load status");
    state = data;
    render();
  } catch (err) {
    $("nextBatchTitle").textContent = "Sync error";
    $("nextBatchDesc").textContent = err.message;
  } finally {
    $("refreshBtn").disabled = false;
    $("refreshBtn").textContent = "Refresh Live";
  }
}

function render() {
  if (!state) return;
  const syncTime = new Date(state.fetchedAt).toLocaleTimeString();
  $("lastSyncText").textContent = ` · Live GitHub sync at ${syncTime}`;
  $("statActive").textContent = String(state.totalRootCount);
  $("statToday").textContent = `${state.todaySolutionCommits} / 6`;
  $("statTodaySub").textContent =
    state.todaySolutionCommits >= 6
      ? `Done for ${state.todayDateIST} (IST)`
      : `Pending on ${state.todayDateIST} (IST)`;
  $("statRemaining").textContent = String(state.suiteRemainingCount);
  $("statRemainingSub").textContent = `${state.suiteCompletedCount}/${state.suiteTotalCount} suite pushed (${Math.ceil(state.suiteRemainingCount / 6)} days left)`;

  const browserToken = Boolean(localStorage.getItem(STORAGE_TOKEN_KEY));
  const readyToPush = state.serverHasToken || browserToken;
  $("statAuth").textContent = readyToPush ? "Ready" : "Setup";
  $("statAuth").style.color = readyToPush ? "var(--green)" : "var(--amber)";
  $("statAuthSub").textContent = state.serverHasToken
    ? "Vercel env GITHUB_TOKEN active"
    : browserToken
    ? "Browser token stored"
    : "Add token in Settings or Vercel env";
  $("authNotice").classList.toggle("hidden", readyToPush);

  const nb = state.nextBatch;
  const pushBtn = $("pushNextBtn");
  if (!nb) {
    $("nextBatchPill").textContent = "ALL COMPLETE";
    $("nextBatchPill").className = "pill pill-done";
    $("nextBatchTitle").textContent = "All 11 queued weeks are pushed!";
    $("nextBatchDesc").textContent = "Time to generate another multi-week batch.";
    pushBtn.disabled = true;
    pushBtn.textContent = "Queue Empty";
    $("nextProblemsGrid").innerHTML = "";
  } else {
    $("nextBatchPill").textContent = state.todaySolutionCommits >= 6 ? "QUEUED FOR NEXT DAY" : "READY FOR TODAY";
    $("nextBatchPill").className = state.todaySolutionCommits >= 6 ? "pill pill-warn" : "pill";
    $("nextBatchTitle").textContent = `Week ${nb.week} · Day ${nb.day} — ${nb.theme}`;
    $("nextBatchDesc").textContent = `${nb.pendingProblems.length} pending solutions ready for sequential commits on main.`;
    pushBtn.disabled = false;
    pushBtn.textContent = `Push Week ${nb.week} Day ${nb.day} (${nb.pendingProblems.length} Solutions)`;
    $("nextProblemsGrid").innerHTML = nb.allProblems
      .map(
        (p) => `
      <div class="prob-card ${p.done ? "done" : ""}">
        <div>
          <div class="prob-title">${p.done ? "[Done] " : ""}LC${String(p.id).padStart(4, "0")} · ${escapeHtml(p.title)}</div>
          <div class="prob-meta">${escapeHtml(p.category)} · ${escapeHtml(p.time)}</div>
        </div>
        <span class="badge badge-${escapeHtml(p.difficulty)}">${escapeHtml(p.difficulty)}</span>
      </div>`
      )
      .join("");
  }

  renderWeeks();
  renderCommits();
}

function renderWeeks() {
  const weeks = (state.weeks || []).filter((w) => {
    if (currentFilter === "completed") return w.status === "completed";
    if (currentFilter === "pending") return w.status !== "completed";
    return true;
  });

  $("weeksContainer").innerHTML = weeks
    .map(
      (wk, idx) => `
    <details class="week-item" ${wk.status === "partial" || (idx === 0 && currentFilter === "all") ? "open" : ""}>
      <summary class="week-summary">
        <div>
          <strong>Week ${String(wk.week).padStart(2, "0")}</strong> · ${escapeHtml(wk.theme)}
        </div>
        <span class="pill ${wk.status === "completed" ? "pill-done" : wk.status === "partial" ? "pill-warn" : ""}">
          ${wk.doneCount}/${wk.totalCount} pushed
        </span>
      </summary>
      <div class="week-days">
        ${wk.days
          .map(
            (d) => `
          <div class="day-box">
            <div class="day-box-head">
              <span>Day ${d.day} (${d.doneCount}/${d.totalCount})</span>
              ${
                d.status !== "completed"
                  ? `<button class="btn btn-small" onclick="submitBatch('${wk.key}', '${d.key}', this)">Push Day ${d.day}</button>`
                  : `<span class="badge badge-Easy">Done</span>`
              }
            </div>
            <ul class="day-prob-list">
              ${d.problems
                .map((p) => `<li class="${p.done ? "done" : ""}">LC${String(p.id).padStart(4, "0")} ${escapeHtml(p.title)}</li>`)
                .join("")}
            </ul>
          </div>`
          )
          .join("")}
      </div>
    </details>`
    )
    .join("");
}

function renderCommits() {
  $("commitsContainer").innerHTML = (state.recentCommits || [])
    .slice(0, 12)
    .map(
      (c) => `
    <div class="commit-row">
      <div>
        <a href="${escapeHtml(c.url)}" target="_blank" rel="noopener"><code>${escapeHtml(c.sha)}</code></a>
        <span> ${escapeHtml(c.message)}</span>
      </div>
      <span class="commit-date">${escapeHtml(c.istDate)}</span>
    </div>`
    )
    .join("");
}

async function submitBatch(weekKey, dayKey, btnEl) {
  const button = btnEl || $("pushNextBtn");
  const origText = button.textContent;
  button.disabled = true;
  button.textContent = "Pushing commits…";
  const log = $("submitLog");
  log.classList.remove("hidden");
  log.innerHTML = "Creating sequential commits on GitHub…";

  try {
    const res = await fetch("/api/submit", {
      method: "POST",
      headers: authHeaders(),
      body: JSON.stringify(weekKey && dayKey ? { weekKey, dayKey } : {}),
    });
    const data = await res.json();
    if (!res.ok || !data.ok) {
      if (res.status === 401 || res.status === 400) openSettings();
      throw new Error(data.error || "Submission failed");
    }

    if (data.alreadyDone) {
      log.innerHTML = `<strong>${escapeHtml(data.message)}</strong>`;
    } else {
      const items = (data.committed || [])
        .map((c) => `<li><a href="${escapeHtml(c.url)}" target="_blank" rel="noopener"><code>${escapeHtml(c.sha)}</code></a> ${escapeHtml(c.commitTitle)}</li>`)
        .join("");
      log.innerHTML = `<strong>Pushed Week ${data.week} Day ${data.day} (${data.committed.length} commits) to GitHub!</strong><ul>${items}</ul>`;
    }
    await fetchStatus();
  } catch (err) {
    log.innerHTML = `<span style="color:var(--red)"><strong>Error:</strong> ${escapeHtml(err.message)}</span>`;
  } finally {
    button.disabled = false;
    button.textContent = origText;
  }
}

async function syncDocs() {
  const btn = $("syncDocsBtn");
  btn.disabled = true;
  btn.textContent = "Dispatching…";
  const log = $("submitLog");
  log.classList.remove("hidden");
  try {
    const res = await fetch("/api/submit", {
      method: "POST",
      headers: authHeaders(),
      body: JSON.stringify({ action: "sync-docs" }),
    });
    const data = await res.json();
    if (!res.ok || !data.ok) throw new Error(data.error || "Sync failed");
    log.innerHTML = `<strong>${escapeHtml(data.message)}</strong>`;
  } catch (err) {
    log.innerHTML = `<span style="color:var(--red)"><strong>Sync Error:</strong> ${escapeHtml(err.message)}</span>`;
  } finally {
    btn.disabled = false;
    btn.textContent = "Sync README & ZIP";
  }
}

function openSettings() {
  $("tokenInput").value = localStorage.getItem(STORAGE_TOKEN_KEY) || "";
  $("pinInput").value = localStorage.getItem(STORAGE_PIN_KEY) || "";
  $("settingsDialog").showModal();
}

function escapeHtml(s) {
  return String(s || "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

$("refreshBtn").addEventListener("click", fetchStatus);
$("pushNextBtn").addEventListener("click", () => submitBatch(null, null, $("pushNextBtn")));
$("syncDocsBtn").addEventListener("click", syncDocs);
$("settingsBtn").addEventListener("click", openSettings);
$("openSettingsInline").addEventListener("click", openSettings);
$("closeSettingsBtn").addEventListener("click", () => $("settingsDialog").close());
$("clearAuthBtn").addEventListener("click", () => {
  localStorage.removeItem(STORAGE_TOKEN_KEY);
  localStorage.removeItem(STORAGE_PIN_KEY);
  $("tokenInput").value = "";
  $("pinInput").value = "";
  $("settingsDialog").close();
  fetchStatus();
});
$("settingsForm").addEventListener("submit", (e) => {
  e.preventDefault();
  const tok = $("tokenInput").value.trim();
  const pin = $("pinInput").value.trim();
  if (tok) localStorage.setItem(STORAGE_TOKEN_KEY, tok);
  if (pin) localStorage.setItem(STORAGE_PIN_KEY, pin);
  $("settingsDialog").close();
  fetchStatus();
});

document.querySelectorAll(".chip").forEach((chip) => {
  chip.addEventListener("click", () => {
    document.querySelectorAll(".chip").forEach((c) => c.classList.remove("active"));
    chip.classList.add("active");
    currentFilter = chip.dataset.filter;
    renderWeeks();
  });
});

document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "visible") fetchStatus();
});

window.submitBatch = submitBatch;
fetchStatus();
