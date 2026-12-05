#!/bin/bash
# =================================================================
# Day 2 LeetCode Submissions (6 Sequential Java Contributions)
# Compatible with Termux (Android) and standard Linux/macOS bash
# =================================================================
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "================================================================"
echo "🚀 Executing Day 2 Submissions (6 Problems in Java)"
echo "================================================================"

if ! command -v git &> /dev/null; then
    echo "[-] Git is not installed. In Termux, run: pkg install git"
    exit 1
fi

echo "[*] Syncing with remote repository..."
git pull --rebase origin main || true

# [1/6] LC0252_MeetingRooms.java
echo "[*] Processing [1/6]: LC0252 Meeting Rooms..."
if [ -f "./LC0252_MeetingRooms.java" ] && git ls-files --error-unmatch "./LC0252_MeetingRooms.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0252_MeetingRooms.java"; then
    echo "    [✓] LC0252_MeetingRooms.java is already committed in git repository."
else
    cp "staging/day2/LC0252_MeetingRooms.java" "./LC0252_MeetingRooms.java"
    git add "LC0252_MeetingRooms.java"
    git commit -m "feat(leetcode): solve LC0252 Meeting Rooms in Java"
    echo "    [+] Committed [1/6]: LC0252 Meeting Rooms"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [2/6] LC0253_MeetingRoomsII.java
echo "[*] Processing [2/6]: LC0253 Meeting Rooms II..."
if [ -f "./LC0253_MeetingRoomsII.java" ] && git ls-files --error-unmatch "./LC0253_MeetingRoomsII.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0253_MeetingRoomsII.java"; then
    echo "    [✓] LC0253_MeetingRoomsII.java is already committed in git repository."
else
    cp "staging/day2/LC0253_MeetingRoomsII.java" "./LC0253_MeetingRoomsII.java"
    git add "LC0253_MeetingRoomsII.java"
    git commit -m "feat(leetcode): solve LC0253 Meeting Rooms II in Java"
    echo "    [+] Committed [2/6]: LC0253 Meeting Rooms II"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [3/6] LC0452_MinArrowsBurstBalloons.java
echo "[*] Processing [3/6]: LC0452 Minimum Number of Arrows to Burst Balloons..."
if [ -f "./LC0452_MinArrowsBurstBalloons.java" ] && git ls-files --error-unmatch "./LC0452_MinArrowsBurstBalloons.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0452_MinArrowsBurstBalloons.java"; then
    echo "    [✓] LC0452_MinArrowsBurstBalloons.java is already committed in git repository."
else
    cp "staging/day2/LC0452_MinArrowsBurstBalloons.java" "./LC0452_MinArrowsBurstBalloons.java"
    git add "LC0452_MinArrowsBurstBalloons.java"
    git commit -m "feat(leetcode): solve LC0452 Minimum Number of Arrows to Burst Balloons in Java"
    echo "    [+] Committed [3/6]: LC0452 Minimum Number of Arrows to Burst Balloons"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [4/6] LC0621_TaskScheduler.java
echo "[*] Processing [4/6]: LC0621 Task Scheduler..."
if [ -f "./LC0621_TaskScheduler.java" ] && git ls-files --error-unmatch "./LC0621_TaskScheduler.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0621_TaskScheduler.java"; then
    echo "    [✓] LC0621_TaskScheduler.java is already committed in git repository."
else
    cp "staging/day2/LC0621_TaskScheduler.java" "./LC0621_TaskScheduler.java"
    git add "LC0621_TaskScheduler.java"
    git commit -m "feat(leetcode): solve LC0621 Task Scheduler in Java"
    echo "    [+] Committed [4/6]: LC0621 Task Scheduler"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [5/6] LC0763_PartitionLabels.java
echo "[*] Processing [5/6]: LC0763 Partition Labels..."
if [ -f "./LC0763_PartitionLabels.java" ] && git ls-files --error-unmatch "./LC0763_PartitionLabels.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0763_PartitionLabels.java"; then
    echo "    [✓] LC0763_PartitionLabels.java is already committed in git repository."
else
    cp "staging/day2/LC0763_PartitionLabels.java" "./LC0763_PartitionLabels.java"
    git add "LC0763_PartitionLabels.java"
    git commit -m "feat(leetcode): solve LC0763 Partition Labels in Java"
    echo "    [+] Committed [5/6]: LC0763 Partition Labels"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [6/6] LC0846_HandOfStraights.java
echo "[*] Processing [6/6]: LC0846 Hand of Straights..."
if [ -f "./LC0846_HandOfStraights.java" ] && git ls-files --error-unmatch "./LC0846_HandOfStraights.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0846_HandOfStraights.java"; then
    echo "    [✓] LC0846_HandOfStraights.java is already committed in git repository."
else
    cp "staging/day2/LC0846_HandOfStraights.java" "./LC0846_HandOfStraights.java"
    git add "LC0846_HandOfStraights.java"
    git commit -m "feat(leetcode): solve LC0846 Hand of Straights in Java"
    echo "    [+] Committed [6/6]: LC0846 Hand of Straights"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

echo "================================================================"
echo "[*] Day 2 commits recorded! Pushing to GitHub..."
echo "================================================================"
git push origin main || git push

echo ""
echo "🎉 [SUCCESS] Day 2 complete! 6 contributions pushed to GitHub."
echo "================================================================"
