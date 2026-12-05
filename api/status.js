const OWNER = process.env.GITHUB_OWNER || "adminsharpcode";
const REPO = process.env.GITHUB_REPO || "leetcode-solutions-java";
const BRANCH = process.env.GITHUB_BRANCH || "main";

function buildHeaders(token, raw = false) {
  const headers = {
    "User-Agent": "leetcode-vercel-control-center",
    Accept: raw ? "application/vnd.github.raw+json" : "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
  };
  if (token) headers.Authorization = `Bearer ${token}`;
  return headers;
}

function toISTDateString(isoStr) {
  const d = new Date(new Date(isoStr).getTime() + 5.5 * 3600 * 1000);
  return d.toISOString().slice(0, 10);
}

module.exports = async function handler(req, res) {
  res.setHeader("Access-Control-Allow-Origin", "*");
  res.setHeader("Access-Control-Allow-Methods", "GET, OPTIONS");
  res.setHeader("Access-Control-Allow-Headers", "Content-Type, X-GitHub-Token, X-Submit-Pin");
  res.setHeader("Cache-Control", "no-store, no-cache, must-revalidate");

  if (req.method === "OPTIONS") return res.status(200).end();
  if (req.method !== "GET") return res.status(405).json({ ok: false, error: "Method not allowed" });

  const headerToken = req.headers["x-github-token"] ? String(req.headers["x-github-token"]).trim() : "";
  const token = process.env.GITHUB_TOKEN || headerToken || "";

  try {
    const [treeRes, manifestRes, commitsRes] = await Promise.all([
      fetch(`https://api.github.com/repos/${OWNER}/${REPO}/git/trees/${BRANCH}`, {
        headers: buildHeaders(token),
      }),
      fetch(`https://api.github.com/repos/${OWNER}/${REPO}/contents/staging/manifest.json?ref=${BRANCH}`, {
        headers: buildHeaders(token, true),
      }),
      fetch(`https://api.github.com/repos/${OWNER}/${REPO}/commits?sha=${BRANCH}&per_page=20`, {
        headers: buildHeaders(token),
      }),
    ]);

    if (!treeRes.ok) {
      const errText = await treeRes.text();
      return res.status(treeRes.status).json({
        ok: false,
        error: `GitHub tree fetch failed (${treeRes.status}): ${errText.slice(0, 200)}`,
      });
    }
    if (!manifestRes.ok) {
      const errText = await manifestRes.text();
      return res.status(manifestRes.status).json({
        ok: false,
        error: `GitHub manifest.json fetch failed (${manifestRes.status}): ${errText.slice(0, 200)}`,
      });
    }

    const treeData = await treeRes.json();
    const manifest = await manifestRes.json();
    const commitsData = commitsRes.ok ? await commitsRes.json() : [];

    const rootSet = new Set(
      (treeData.tree || [])
        .filter((item) => item.type === "blob" && /^LC\d+.*\.java$/.test(item.path))
        .map((item) => item.path)
    );

    const todayIST = toISTDateString(new Date().toISOString());
    let todaySolutionCommits = 0;
    const recentCommits = (Array.isArray(commitsData) ? commitsData : []).map((c) => {
      const msg = (c.commit && c.commit.message) || "";
      const dateIso = (c.commit && c.commit.author && c.commit.author.date) || "";
      const istDate = dateIso ? toISTDateString(dateIso) : "";
      const isSolutionCommit = /^feat\(leetcode\):/i.test(msg);
      if (istDate === todayIST && isSolutionCommit) todaySolutionCommits++;
      return {
        sha: (c.sha || "").slice(0, 7),
        message: msg.split("\n")[0],
        dateIso,
        istDate,
        url: c.html_url,
        isSolutionCommit,
      };
    });

    let totalQueued = 0;
    let totalSuiteCompleted = 0;
    let nextBatch = null;

    const weeks = (manifest.weeks || []).map((wk) => {
      let weekDone = 0;
      let weekTotal = 0;

      const days = (wk.days || []).map((d) => {
        let dayDone = 0;
        const problems = (d.problems || []).map((p) => {
          const done = rootSet.has(p.filename);
          if (done) dayDone++;
          return {
            id: p.id,
            title: p.title,
            difficulty: p.difficulty,
            category: p.category,
            time: p.time,
            space: p.space,
            filename: p.filename,
            commitTitle: p.commitTitle,
            stagingPath: p.stagingPath,
            done,
          };
        });

        const dayTotal = problems.length;
        weekDone += dayDone;
        weekTotal += dayTotal;
        totalQueued += dayTotal;
        totalSuiteCompleted += dayDone;

        const status = dayDone === dayTotal && dayTotal > 0 ? "completed" : dayDone > 0 ? "partial" : "queued";
        if (status !== "completed" && !nextBatch) {
          nextBatch = {
            week: wk.week,
            weekKey: wk.key,
            theme: wk.theme,
            day: d.day,
            dayKey: d.key,
            doneCount: dayDone,
            totalCount: dayTotal,
            pendingProblems: problems.filter((p) => !p.done),
            allProblems: problems,
          };
        }

        return {
          day: d.day,
          key: d.key,
          doneCount: dayDone,
          totalCount: dayTotal,
          status,
          problems,
        };
      });

      return {
        week: wk.week,
        key: wk.key,
        theme: wk.theme,
        doneCount: weekDone,
        totalCount: weekTotal,
        status: weekDone === weekTotal && weekTotal > 0 ? "completed" : weekDone > 0 ? "partial" : "queued",
        days,
      };
    });

    return res.status(200).json({
      ok: true,
      repo: `${OWNER}/${REPO}`,
      branch: BRANCH,
      serverHasToken: Boolean(process.env.GITHUB_TOKEN),
      pinRequired: Boolean(process.env.SUBMIT_PIN),
      hasActiveAuth: Boolean(token),
      totalRootCount: rootSet.size,
      suiteCompletedCount: totalSuiteCompleted,
      suiteTotalCount: totalQueued,
      suiteRemainingCount: totalQueued - totalSuiteCompleted,
      todayDateIST: todayIST,
      todaySolutionCommits,
      nextBatch,
      weeks,
      recentCommits,
      fetchedAt: new Date().toISOString(),
    });
  } catch (err) {
    return res.status(500).json({ ok: false, error: err.message || "Unexpected server error" });
  }
};
