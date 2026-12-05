"""
build_10_week_suite.py
Unifies Week 4 (existing) + Weeks 5-14 (10 new weeks = 420 new problems)
into staging/week04..staging/week14, generates staging/manifest.json,
and updates auto_submit.sh, run_day.sh, and scripts/detector.py for multi-week automation.
"""

import importlib
import json
import os
import re
import shutil
import sys

ROOT = r"E:\LeetCode-Solutions-Java"
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
sys.path.insert(0, SCRIPTS_DIR)

import build_full_week4_suite as week04_mod


def parse_java_meta(filename, code):
    m = re.search(r"Problem:\s*(\d+)\.\s*([^\n\r]+)", code)
    pid = int(m.group(1)) if m else int(re.match(r"LC(\d+)", filename).group(1))
    title = m.group(2).strip() if m else filename
    dm = re.search(r"Difficulty:\s*([^\n\r]+)", code)
    diff = dm.group(1).strip() if dm else "Medium"
    cm = re.search(r"Category:\s*([^\n\r]+)", code)
    cat = cm.group(1).strip() if cm else "Algorithms"
    tm = re.search(r"Time Complexity:\s*([^\n\r]+)", code)
    tc = tm.group(1).strip() if tm else "O(N)"
    sm = re.search(r"Space Complexity:\s*([^\n\r]+)", code)
    sc = sm.group(1).strip() if sm else "O(1)"
    return {
        "id": pid,
        "title": title,
        "difficulty": diff,
        "category": cat,
        "time": tc,
        "space": sc,
        "filename": filename,
    }


def load_all_weeks():
    weeks = [
        {
            "week": 4,
            "key": "week04",
            "theme": "Backtracking, Greedy, 2D DP, Shortest Paths & Heaps",
            "days": week04_mod.PROBLEMS,
        }
    ]
    for w in range(5, 15):
        mod = importlib.import_module(f"weeks.week{w:02d}")
        weeks.append({
            "week": mod.WEEK_NUM,
            "key": f"week{w:02d}",
            "theme": mod.WEEK_THEME,
            "days": mod.DAYS,
        })
    return weeks


def verify_uniqueness(weeks):
    existing_root_ids = {}
    for f in os.listdir(ROOT):
        m = re.match(r"LC(\d+)_.*\.java$", f)
        if m:
            existing_root_ids[int(m.group(1))] = f

    week4_day1_ids = {
        int(re.match(r"LC(\d+)", fname).group(1))
        for fname, _, _ in weeks[0]["days"][1]
    }
    pre_existing_ids = {
        pid: fname for pid, fname in existing_root_ids.items()
        if pid not in week4_day1_ids
    }

    seen_suite_ids = {}
    for wk in weeks:
        for d in range(1, 8):
            probs = wk["days"][d]
            assert len(probs) == 6, f"{wk['key']} day{d} has {len(probs)} problems != 6"
            for fname, commit_title, code in probs:
                m = re.match(r"LC(\d+)_[A-Za-z0-9]+\.java$", fname)
                assert m, f"Invalid filename: {fname}"
                pid = int(m.group(1))
                assert pid not in pre_existing_ids, (
                    f"Duplicate ID {pid} in {wk['key']}/day{d} collides with root file {pre_existing_ids[pid]}"
                )
                assert pid not in seen_suite_ids, (
                    f"Duplicate ID {pid} ({fname}) in {wk['key']}/day{d} collides with {seen_suite_ids[pid]}"
                )
                seen_suite_ids[pid] = f"{wk['key']}/day{d}/{fname}"

    print(
        f"[✓] Verified {len(seen_suite_ids)} suite problems across {len(weeks)} weeks "
        f"(Weeks 4-14) with 0 collisions against {len(pre_existing_ids)} pre-existing root solutions."
    )


def build_staging_and_manifest(weeks):
    staging_root = os.path.join(ROOT, "staging")
    if os.path.isdir(staging_root):
        shutil.rmtree(staging_root)
    os.makedirs(staging_root, exist_ok=True)

    manifest = {
        "repo": "adminsharpcode/leetcode-solutions-java",
        "branch": "main",
        "weeks": []
    }

    total_written = 0
    for wk in weeks:
        wk_dir = os.path.join(staging_root, wk["key"])
        wk_entry = {
            "week": wk["week"],
            "key": wk["key"],
            "theme": wk["theme"],
            "days": []
        }
        for day_num in range(1, 8):
            day_dir = os.path.join(wk_dir, f"day{day_num}")
            os.makedirs(day_dir, exist_ok=True)
            day_entry = {
                "day": day_num,
                "key": f"day{day_num}",
                "problems": []
            }
            for fname, commit_title, code in wk["days"][day_num]:
                fpath = os.path.join(day_dir, fname)
                with open(fpath, "w", encoding="utf-8", newline="\n") as f:
                    f.write(code.strip() + "\n")
                total_written += 1
                meta = parse_java_meta(fname, code)
                meta["commitTitle"] = commit_title
                meta["stagingPath"] = f"staging/{wk['key']}/day{day_num}/{fname}"
                day_entry["problems"].append(meta)
            wk_entry["days"].append(day_entry)
        manifest["weeks"].append(wk_entry)

    manifest_path = os.path.join(staging_root, "manifest.json")
    with open(manifest_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, indent=2)
    print(f"[+] Wrote {total_written} Java files into staging/week04..week14 and generated staging/manifest.json.")


def write_updated_automation_scripts():
    auto_sh = os.path.join(ROOT, "auto_submit.sh")
    auto_content = """#!/bin/bash
# =================================================================
# Multi-Week Auto-Detector & Daily Submissions Engine (Weeks 4-14)
# Scans staging/week*/day* in order, detects what is already in root,
# and pushes the next pending 6-problem daily batch.
# Compatible with Termux (Android), Git Bash/sh (Windows), and Linux.
# =================================================================
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
cd "$SCRIPT_DIR"

echo "================================================================"
echo "LeetCode Multi-Week Auto-Detector & Submission Engine"
echo "================================================================"

if ! command -v git >/dev/null 2>&1; then
    echo "[-] Git is not installed."
    exit 1
fi

echo "[*] Syncing latest status from GitHub..."
git pull --rebase origin main 2>/dev/null || true

TOTAL_ROOT=$(find . -maxdepth 1 -name "LC*.java" | wc -l | tr -d ' ')
echo "[*] Total Java solutions active in root: $TOTAL_ROOT"
echo "----------------------------------------------------------------"

NEXT_WEEK=""
NEXT_DAY=""
ALL_DONE=true

for wk_dir in staging/week*; do
    [ -d "$wk_dir" ] || continue
    WK_NAME="${wk_dir##*/}"
    WK_DONE=0
    WK_TOTAL=0
    WK_PENDING_FIRST=""

    for day_dir in "$wk_dir"/day*; do
        [ -d "$day_dir" ] || continue
        DAY_NAME="${day_dir##*/}"
        D_TOTAL=0
        D_DONE=0
        for f in "$day_dir"/LC*.java; do
            [ -e "$f" ] || continue
            D_TOTAL=$((D_TOTAL + 1))
            WK_TOTAL=$((WK_TOTAL + 1))
            BNAME="${f##*/}"
            if [ -f "./$BNAME" ]; then
                D_DONE=$((D_DONE + 1))
                WK_DONE=$((WK_DONE + 1))
            fi
        done
        if [ "$D_DONE" -lt "$D_TOTAL" ]; then
            ALL_DONE=false
            if [ -z "$WK_PENDING_FIRST" ]; then
                WK_PENDING_FIRST="$DAY_NAME ($D_DONE/$D_TOTAL)"
            fi
            if [ -z "$NEXT_WEEK" ]; then
                NEXT_WEEK="$WK_NAME"
                NEXT_DAY="$DAY_NAME"
            fi
        fi
    done

    if [ "$WK_DONE" -eq "$WK_TOTAL" ] && [ "$WK_TOTAL" -gt 0 ]; then
        echo "  [OK] $WK_NAME: Completed ($WK_DONE/$WK_TOTAL)"
    elif [ "$WK_DONE" -gt 0 ]; then
        echo "  [>>] $WK_NAME: In Progress ($WK_DONE/$WK_TOTAL) - Next: $WK_PENDING_FIRST"
    else
        echo "  [  ] $WK_NAME: Queued (0/$WK_TOTAL)"
    fi
done

echo "----------------------------------------------------------------"

if [ "$1" = "status" ] || [ "$1" = "--status" ] || [ "$1" = "-s" ]; then
    if [ "$ALL_DONE" = true ]; then
        echo "ALL WEEKS COMPLETE! Nothing pending to submit."
    else
        echo "NEXT BATCH QUEUED: $NEXT_WEEK / $NEXT_DAY"
    fi
    exit 0
fi

TARGET_WEEK="$NEXT_WEEK"
TARGET_DAY="$NEXT_DAY"

if [ -n "$1" ] && [ "$1" != "auto" ] && [ "$1" != "--auto" ]; then
    if [ -n "$2" ]; then
        TARGET_WEEK="$1"
        TARGET_DAY="day${2#day}"
    else
        TARGET_DAY="day${1#day}"
    fi
    ALL_DONE=false
fi

if [ "$ALL_DONE" = true ] || [ -z "$TARGET_WEEK" ]; then
    echo "ALL QUEUED BATCHES COMPLETE!"
    exit 0
fi

TARGET_DIR="staging/$TARGET_WEEK/$TARGET_DAY"
if [ ! -d "$TARGET_DIR" ]; then
    echo "[-] Error: $TARGET_DIR not found!"
    exit 1
fi

echo "Executing $TARGET_WEEK / $TARGET_DAY ..."
COUNT=0
for f in "$TARGET_DIR"/LC*.java; do
    [ -e "$f" ] || continue
    COUNT=$((COUNT + 1))
    BNAME="${f##*/}"
    PROB_TITLE=$(sed -n 's/^ \* Problem: \([0-9]*\)\. \(.*\)$/LC\1 \2/p' "$f" | head -n 1)
    if [ -z "$PROB_TITLE" ]; then
        PROB_TITLE="${BNAME%%_*}"
    else
        NUM_PART=$(echo "$PROB_TITLE" | cut -d' ' -f1 | sed 's/LC//')
        TITLE_PART=$(echo "$PROB_TITLE" | cut -d' ' -f2-)
        PROB_TITLE=$(printf "LC%04d %s" "$NUM_PART" "$TITLE_PART")
    fi

    echo "[*] Processing [$COUNT]: $PROB_TITLE ($BNAME)..."
    if [ -f "./$BNAME" ] && git ls-files --error-unmatch "./$BNAME" >/dev/null 2>&1 && git diff --quiet HEAD -- "./$BNAME"; then
        echo "    [OK] Already committed."
    else
        cp "$f" "./$BNAME"
        git add "$BNAME"
        git commit -m "feat(leetcode): solve $PROB_TITLE in Java"
        echo "    [+] Committed $PROB_TITLE"
        command -v sleep >/dev/null 2>&1 && sleep 1 || true
    fi
done

echo "[*] Pushing $TARGET_WEEK / $TARGET_DAY commits to GitHub..."
git push origin main || git push
echo "[SUCCESS] $TARGET_WEEK / $TARGET_DAY complete!"
"""
    with open(auto_sh, "wb") as f:
        f.write(auto_content.encode("utf-8"))

    run_sh = os.path.join(ROOT, "run_day.sh")
    run_content = """#!/bin/bash
set -e
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
cd "$SCRIPT_DIR"
sh auto_submit.sh "$@"
"""
    with open(run_sh, "wb") as f:
        f.write(run_content.encode("utf-8"))

    det_py = os.path.join(ROOT, "scripts", "detector.py")
    det_content = '''"""
detector.py
Scans staging/week04..staging/week14 (and staging/manifest.json) to report active vs queued solutions.
"""

import json
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MANIFEST = os.path.join(ROOT, "staging", "manifest.json")


def get_root_solutions():
    return {f for f in os.listdir(ROOT) if f.startswith("LC") and f.endswith(".java")}


def report_status():
    root_sols = get_root_solutions()
    with open(MANIFEST, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    print("=" * 68)
    print("LEETCODE MULTI-WEEK UPLOAD DETECTOR (Weeks 4-14)")
    print("=" * 68)
    print(f"Total Java solutions active in root: {len(root_sols)}")
    print("-" * 68)

    next_batch = None
    total_queued = 0
    total_done = 0

    for wk in manifest["weeks"]:
        wk_done = 0
        wk_total = 0
        first_pending_day = None
        for d in wk["days"]:
            d_done = sum(1 for p in d["problems"] if p["filename"] in root_sols)
            d_total = len(d["problems"])
            wk_done += d_done
            wk_total += d_total
            total_queued += d_total
            total_done += d_done
            if d_done < d_total and first_pending_day is None:
                first_pending_day = (d["day"], d_done, d_total)
            if d_done < d_total and next_batch is None:
                next_batch = (wk["key"], d["key"], wk["theme"], d["problems"])

        if wk_done == wk_total:
            status = f"[DONE] ({wk_done}/{wk_total})"
        elif wk_done > 0:
            status = f"[ACTIVE] ({wk_done}/{wk_total}) -> next Day {first_pending_day[0]} ({first_pending_day[1]}/{first_pending_day[2]})"
        else:
            status = f"[QUEUED] (0/{wk_total})"
        print(f"  Week {wk['week']:02d} | {wk['theme']:<42} | {status}")

    print("-" * 68)
    print(f"Suite Progress: {total_done}/{total_queued} completed | {total_queued - total_done} remaining")
    if next_batch:
        wk_key, d_key, theme, probs = next_batch
        print(f"NEXT BATCH RECOMMENDED: {wk_key.upper()} / {d_key.upper()} ({theme})")
        for p in probs:
            mark = "[x]" if p["filename"] in root_sols else "[ ]"
            print(f"   {mark} {p['filename']}")
    else:
        print("ALL STAGING WEEKS FULLY SUBMITTED!")
    print("=" * 68)
    return next_batch


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("--run-next", "-r", "auto"):
        nb = report_status()
        if nb:
            subprocess.run(["sh", os.path.join(ROOT, "auto_submit.sh")], check=True)
    else:
        report_status()
'''
    with open(det_py, "wb") as f:
        f.write(det_content.encode("utf-8"))
    print("[+] Updated auto_submit.sh, run_day.sh, and scripts/detector.py.")


if __name__ == "__main__":
    weeks = load_all_weeks()
    verify_uniqueness(weeks)
    build_staging_and_manifest(weeks)
    write_updated_automation_scripts()
    print("\n[+] Full 11-week suite (462 problems across Weeks 4-14) ready!")
