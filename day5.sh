#!/bin/bash
# =================================================================
# Day 5 LeetCode Submissions (6 Sequential Java Contributions)
# Compatible with Termux (Android) and standard Linux/macOS bash
# =================================================================
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "================================================================"
echo "🚀 Executing Day 5 Submissions (6 Problems in Java)"
echo "================================================================"

if ! command -v git &> /dev/null; then
    echo "[-] Git is not installed. In Termux, run: pkg install git"
    exit 1
fi

echo "[*] Syncing with remote repository..."
git pull --rebase origin main || true

# [1/6] LC0264_UglyNumberII.java
echo "[*] Processing [1/6]: LC0264 Ugly Number II..."
if [ -f "./LC0264_UglyNumberII.java" ] && git ls-files --error-unmatch "./LC0264_UglyNumberII.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0264_UglyNumberII.java"; then
    echo "    [✓] LC0264_UglyNumberII.java is already committed in git repository."
else
    cp "staging/day5/LC0264_UglyNumberII.java" "./LC0264_UglyNumberII.java"
    git add "LC0264_UglyNumberII.java"
    git commit -m "feat(leetcode): solve LC0264 Ugly Number II in Java"
    echo "    [+] Committed [1/6]: LC0264 Ugly Number II"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [2/6] LC0355_DesignTwitter.java
echo "[*] Processing [2/6]: LC0355 Design Twitter..."
if [ -f "./LC0355_DesignTwitter.java" ] && git ls-files --error-unmatch "./LC0355_DesignTwitter.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0355_DesignTwitter.java"; then
    echo "    [✓] LC0355_DesignTwitter.java is already committed in git repository."
else
    cp "staging/day5/LC0355_DesignTwitter.java" "./LC0355_DesignTwitter.java"
    git add "LC0355_DesignTwitter.java"
    git commit -m "feat(leetcode): solve LC0355 Design Twitter in Java"
    echo "    [+] Committed [2/6]: LC0355 Design Twitter"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [3/6] LC0502_IPO.java
echo "[*] Processing [3/6]: LC0502 IPO..."
if [ -f "./LC0502_IPO.java" ] && git ls-files --error-unmatch "./LC0502_IPO.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0502_IPO.java"; then
    echo "    [✓] LC0502_IPO.java is already committed in git repository."
else
    cp "staging/day5/LC0502_IPO.java" "./LC0502_IPO.java"
    git add "LC0502_IPO.java"
    git commit -m "feat(leetcode): solve LC0502 IPO in Java"
    echo "    [+] Committed [3/6]: LC0502 IPO"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [4/6] LC0692_TopKFrequentWords.java
echo "[*] Processing [4/6]: LC0692 Top K Frequent Words..."
if [ -f "./LC0692_TopKFrequentWords.java" ] && git ls-files --error-unmatch "./LC0692_TopKFrequentWords.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0692_TopKFrequentWords.java"; then
    echo "    [✓] LC0692_TopKFrequentWords.java is already committed in git repository."
else
    cp "staging/day5/LC0692_TopKFrequentWords.java" "./LC0692_TopKFrequentWords.java"
    git add "LC0692_TopKFrequentWords.java"
    git commit -m "feat(leetcode): solve LC0692 Top K Frequent Words in Java"
    echo "    [+] Committed [4/6]: LC0692 Top K Frequent Words"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [5/6] LC0703_KthLargestElementInStream.java
echo "[*] Processing [5/6]: LC0703 Kth Largest Element in a Stream..."
if [ -f "./LC0703_KthLargestElementInStream.java" ] && git ls-files --error-unmatch "./LC0703_KthLargestElementInStream.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0703_KthLargestElementInStream.java"; then
    echo "    [✓] LC0703_KthLargestElementInStream.java is already committed in git repository."
else
    cp "staging/day5/LC0703_KthLargestElementInStream.java" "./LC0703_KthLargestElementInStream.java"
    git add "LC0703_KthLargestElementInStream.java"
    git commit -m "feat(leetcode): solve LC0703 Kth Largest Element in a Stream in Java"
    echo "    [+] Committed [5/6]: LC0703 Kth Largest Element in a Stream"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [6/6] LC0973_KClosestPointsToOrigin.java
echo "[*] Processing [6/6]: LC0973 K Closest Points to Origin..."
if [ -f "./LC0973_KClosestPointsToOrigin.java" ] && git ls-files --error-unmatch "./LC0973_KClosestPointsToOrigin.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0973_KClosestPointsToOrigin.java"; then
    echo "    [✓] LC0973_KClosestPointsToOrigin.java is already committed in git repository."
else
    cp "staging/day5/LC0973_KClosestPointsToOrigin.java" "./LC0973_KClosestPointsToOrigin.java"
    git add "LC0973_KClosestPointsToOrigin.java"
    git commit -m "feat(leetcode): solve LC0973 K Closest Points to Origin in Java"
    echo "    [+] Committed [6/6]: LC0973 K Closest Points to Origin"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

echo "================================================================"
echo "[*] Day 5 commits recorded! Pushing to GitHub..."
echo "================================================================"
git push origin main || git push

echo ""
echo "🎉 [SUCCESS] Day 5 complete! 6 contributions pushed to GitHub."
echo "================================================================"
