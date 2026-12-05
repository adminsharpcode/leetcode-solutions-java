"""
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
