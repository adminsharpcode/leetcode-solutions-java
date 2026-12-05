#!/bin/bash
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
    PROB_TITLE=$(sed -n 's/^ \* Problem: \([0-9]*\)\. \(.*\)$/LC /p' "$f" | head -n 1)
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
