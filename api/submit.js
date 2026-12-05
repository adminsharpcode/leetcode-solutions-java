const OWNER = process.env.GITHUB_OWNER || "adminsharpcode";
const REPO = process.env.GITHUB_REPO || "leetcode-solutions-java";
const BRANCH = process.env.GITHUB_BRANCH || "main";
const AUTHOR_NAME = process.env.GIT_AUTHOR_NAME || "adminsharpcode";
const AUTHOR_EMAIL = process.env.GIT_AUTHOR_EMAIL || "57152749+adminsharpcode@users.noreply.github.com";

function ghHeaders(token, raw = false) {
  return {
    "User-Agent": "leetcode-vercel-control-center",
    Accept: raw ? "application/vnd.github.raw+json" : "application/vnd.github+json",
    Authorization: `Bearer ${token}`,
    "X-GitHub-Api-Version": "2022-11-28",
  };
}

const delay = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

module.exports = async function handler(req, res) {
  res.setHeader("Access-Control-Allow-Origin", "*");
  res.setHeader("Access-Control-Allow-Methods", "POST, OPTIONS");
  res.setHeader("Access-Control-Allow-Headers", "Content-Type, X-GitHub-Token, X-Submit-Pin");
  res.setHeader("Cache-Control", "no-store, no-cache, must-revalidate");

  if (req.method === "OPTIONS") return res.status(200).end();
  if (req.method !== "POST") return res.status(405).json({ ok: false, error: "Method not allowed" });

  let body = req.body || {};
  if (typeof body === "string") {
    try { body = JSON.parse(body); } catch { body = {}; }
  }

  const requiredPin = process.env.SUBMIT_PIN || "";
  const suppliedPin = String(body.pin || req.headers["x-submit-pin"] || "").trim();
  if (requiredPin && suppliedPin !== requiredPin) {
    return res.status(401).json({ ok: false, error: "Invalid dashboard PIN." });
  }

  const headerToken = req.headers["x-github-token"] ? String(req.headers["x-github-token"]).trim() : "";
  const token = process.env.GITHUB_TOKEN || headerToken || "";
  if (!token) {
    return res.status(400).json({
      ok: false,
      error: "No GITHUB_TOKEN configured on Vercel or in browser settings.",
    });
  }

  try {
    // 1. Optional docs sync action via GitHub Actions workflow_dispatch
    if (body.action === "sync-docs") {
      const wfRes = await fetch(
        `https://api.github.com/repos/${OWNER}/${REPO}/actions/workflows/sync-catalog.yml/dispatches`,
        {
          method: "POST",
          headers: { ...ghHeaders(token), "Content-Type": "application/json" },
          body: JSON.stringify({ ref: BRANCH }),
        }
      );
      if (!wfRes.ok) {
        const txt = await wfRes.text();
        return res.status(wfRes.status).json({ ok: false, error: `Sync workflow failed: ${txt}` });
      }
      return res.status(200).json({ ok: true, message: "Catalog & ZIP sync workflow dispatched on GitHub." });
    }

    // 2. Fetch root tree + manifest fresh from main
    const [treeRes, manifestRes] = await Promise.all([
      fetch(`https://api.github.com/repos/${OWNER}/${REPO}/git/trees/${BRANCH}`, {
        headers: ghHeaders(token),
      }),
      fetch(`https://api.github.com/repos/${OWNER}/${REPO}/contents/staging/manifest.json?ref=${BRANCH}`, {
        headers: ghHeaders(token, true),
      }),
    ]);

    if (!treeRes.ok || !manifestRes.ok) {
      return res.status(502).json({ ok: false, error: "Failed to read repository state from GitHub." });
    }

    const treeData = await treeRes.json();
    const manifest = await manifestRes.json();
    const rootSet = new Set(
      (treeData.tree || [])
        .filter((item) => item.type === "blob" && /^LC\d+.*\.java$/.test(item.path))
        .map((item) => item.path)
    );

    // 3. Select requested week/day OR auto-detect next pending day
    let targetWeek = null;
    let targetDay = null;

    if (body.weekKey && body.dayKey) {
      targetWeek = (manifest.weeks || []).find((w) => w.key === body.weekKey);
      if (targetWeek) targetDay = (targetWeek.days || []).find((d) => d.key === body.dayKey);
      if (!targetWeek || !targetDay) {
        return res.status(404).json({ ok: false, error: `Batch ${body.weekKey}/${body.dayKey} not found.` });
      }
    } else {
      for (const wk of manifest.weeks || []) {
        for (const d of wk.days || []) {
          const pending = (d.problems || []).filter((p) => !rootSet.has(p.filename));
          if (pending.length > 0) {
            targetWeek = wk;
            targetDay = d;
            break;
          }
        }
        if (targetDay) break;
      }
    }

    if (!targetWeek || !targetDay) {
      return res.status(200).json({
        ok: true,
        alreadyDone: true,
        message: "All queued weeks are already 100% submitted!",
        committed: [],
      });
    }

    const pending = (targetDay.problems || []).filter((p) => !rootSet.has(p.filename));
    if (pending.length === 0) {
      return res.status(200).json({
        ok: true,
        alreadyDone: true,
        weekKey: targetWeek.key,
        dayKey: targetDay.key,
        message: `${targetWeek.key} / ${targetDay.key} is already committed!`,
        committed: [],
      });
    }

    // 4. Sequentially commit each pending Java file from staging to root via GitHub Contents API
    const committed = [];
    const skipped = [];

    for (let i = 0; i < pending.length; i++) {
      const prob = pending[i];
      const srcRes = await fetch(
        `https://api.github.com/repos/${OWNER}/${REPO}/contents/${prob.stagingPath}?ref=${BRANCH}`,
        { headers: ghHeaders(token) }
      );
      if (!srcRes.ok) {
        const errTxt = await srcRes.text();
        return res.status(502).json({
          ok: false,
          error: `Could not read ${prob.stagingPath}: ${errTxt.slice(0, 200)}`,
          committed,
        });
      }
      const srcJson = await srcRes.json();
      const base64Content = String(srcJson.content || "").replace(/\s+/g, "");

      const commitMessage = `feat(leetcode): solve ${prob.commitTitle} in Java`;
      const putRes = await fetch(
        `https://api.github.com/repos/${OWNER}/${REPO}/contents/${prob.filename}`,
        {
          method: "PUT",
          headers: { ...ghHeaders(token), "Content-Type": "application/json" },
          body: JSON.stringify({
            message: commitMessage,
            content: base64Content,
            branch: BRANCH,
            author: { name: AUTHOR_NAME, email: AUTHOR_EMAIL },
            committer: { name: AUTHOR_NAME, email: AUTHOR_EMAIL },
          }),
        }
      );

      if (putRes.status === 422) {
        skipped.push(prob.filename);
        continue;
      }
      if (!putRes.ok) {
        const errTxt = await putRes.text();
        return res.status(putRes.status).json({
          ok: false,
          error: `GitHub commit failed on ${prob.filename} (${putRes.status}): ${errTxt.slice(0, 200)}`,
          committed,
        });
      }

      const putJson = await putRes.json();
      committed.push({
        id: prob.id,
        filename: prob.filename,
        commitTitle: prob.commitTitle,
        sha: putJson.commit && putJson.commit.sha ? putJson.commit.sha.slice(0, 7) : "",
        url: putJson.commit ? putJson.commit.html_url : "",
      });

      if (i < pending.length - 1) await delay(250);
    }

    return res.status(200).json({
      ok: true,
      week: targetWeek.week,
      weekKey: targetWeek.key,
      theme: targetWeek.theme,
      day: targetDay.day,
      dayKey: targetDay.key,
      committed,
      skipped,
      totalCommittedNow: rootSet.size + committed.length,
    });
  } catch (err) {
    return res.status(500).json({ ok: false, error: err.message || "Submission failed" });
  }
};
