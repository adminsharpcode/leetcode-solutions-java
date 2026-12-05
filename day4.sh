#!/bin/bash
# =================================================================
# Day 4 LeetCode Submissions (6 Sequential Java Contributions)
# Compatible with Termux (Android) and standard Linux/macOS bash
# =================================================================
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "================================================================"
echo "🚀 Executing Day 4 Submissions (6 Problems in Java)"
echo "================================================================"

if ! command -v git &> /dev/null; then
    echo "[-] Git is not installed. In Termux, run: pkg install git"
    exit 1
fi

echo "[*] Syncing with remote repository..."
git pull --rebase origin main || true

# [1/6] LC0684_RedundantConnection.java
echo "[*] Processing [1/6]: LC0684 Redundant Connection..."
if [ -f "./LC0684_RedundantConnection.java" ] && git ls-files --error-unmatch "./LC0684_RedundantConnection.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0684_RedundantConnection.java"; then
    echo "    [✓] LC0684_RedundantConnection.java is already committed in git repository."
else
    cp "staging/day4/LC0684_RedundantConnection.java" "./LC0684_RedundantConnection.java"
    git add "LC0684_RedundantConnection.java"
    git commit -m "feat(leetcode): solve LC0684 Redundant Connection in Java"
    echo "    [+] Committed [1/6]: LC0684 Redundant Connection"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [2/6] LC0743_NetworkDelayTime.java
echo "[*] Processing [2/6]: LC0743 Network Delay Time..."
if [ -f "./LC0743_NetworkDelayTime.java" ] && git ls-files --error-unmatch "./LC0743_NetworkDelayTime.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0743_NetworkDelayTime.java"; then
    echo "    [✓] LC0743_NetworkDelayTime.java is already committed in git repository."
else
    cp "staging/day4/LC0743_NetworkDelayTime.java" "./LC0743_NetworkDelayTime.java"
    git add "LC0743_NetworkDelayTime.java"
    git commit -m "feat(leetcode): solve LC0743 Network Delay Time in Java"
    echo "    [+] Committed [2/6]: LC0743 Network Delay Time"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [3/6] LC0787_CheapestFlightsWithinKStops.java
echo "[*] Processing [3/6]: LC0787 Cheapest Flights Within K Stops..."
if [ -f "./LC0787_CheapestFlightsWithinKStops.java" ] && git ls-files --error-unmatch "./LC0787_CheapestFlightsWithinKStops.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0787_CheapestFlightsWithinKStops.java"; then
    echo "    [✓] LC0787_CheapestFlightsWithinKStops.java is already committed in git repository."
else
    cp "staging/day4/LC0787_CheapestFlightsWithinKStops.java" "./LC0787_CheapestFlightsWithinKStops.java"
    git add "LC0787_CheapestFlightsWithinKStops.java"
    git commit -m "feat(leetcode): solve LC0787 Cheapest Flights Within K Stops in Java"
    echo "    [+] Committed [3/6]: LC0787 Cheapest Flights Within K Stops"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [4/6] LC0994_RottingOranges.java
echo "[*] Processing [4/6]: LC0994 Rotting Oranges..."
if [ -f "./LC0994_RottingOranges.java" ] && git ls-files --error-unmatch "./LC0994_RottingOranges.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0994_RottingOranges.java"; then
    echo "    [✓] LC0994_RottingOranges.java is already committed in git repository."
else
    cp "staging/day4/LC0994_RottingOranges.java" "./LC0994_RottingOranges.java"
    git add "LC0994_RottingOranges.java"
    git commit -m "feat(leetcode): solve LC0994 Rotting Oranges in Java"
    echo "    [+] Committed [4/6]: LC0994 Rotting Oranges"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [5/6] LC1091_ShortestPathBinaryMatrix.java
echo "[*] Processing [5/6]: LC1091 Shortest Path in Binary Matrix..."
if [ -f "./LC1091_ShortestPathBinaryMatrix.java" ] && git ls-files --error-unmatch "./LC1091_ShortestPathBinaryMatrix.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC1091_ShortestPathBinaryMatrix.java"; then
    echo "    [✓] LC1091_ShortestPathBinaryMatrix.java is already committed in git repository."
else
    cp "staging/day4/LC1091_ShortestPathBinaryMatrix.java" "./LC1091_ShortestPathBinaryMatrix.java"
    git add "LC1091_ShortestPathBinaryMatrix.java"
    git commit -m "feat(leetcode): solve LC1091 Shortest Path in Binary Matrix in Java"
    echo "    [+] Committed [5/6]: LC1091 Shortest Path in Binary Matrix"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [6/6] LC1584_MinCostConnectAllPoints.java
echo "[*] Processing [6/6]: LC1584 Min Cost to Connect All Points..."
if [ -f "./LC1584_MinCostConnectAllPoints.java" ] && git ls-files --error-unmatch "./LC1584_MinCostConnectAllPoints.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC1584_MinCostConnectAllPoints.java"; then
    echo "    [✓] LC1584_MinCostConnectAllPoints.java is already committed in git repository."
else
    cp "staging/day4/LC1584_MinCostConnectAllPoints.java" "./LC1584_MinCostConnectAllPoints.java"
    git add "LC1584_MinCostConnectAllPoints.java"
    git commit -m "feat(leetcode): solve LC1584 Min Cost to Connect All Points in Java"
    echo "    [+] Committed [6/6]: LC1584 Min Cost to Connect All Points"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

echo "================================================================"
echo "[*] Day 4 commits recorded! Pushing to GitHub..."
echo "================================================================"
git push origin main || git push

echo ""
echo "🎉 [SUCCESS] Day 4 complete! 6 contributions pushed to GitHub."
echo "================================================================"
