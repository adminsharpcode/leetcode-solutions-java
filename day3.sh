#!/bin/bash
# =================================================================
# Day 3 LeetCode Submissions (6 Sequential Java Contributions)
# Compatible with Termux (Android) and standard Linux/macOS bash
# =================================================================
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "================================================================"
echo "🚀 Executing Day 3 Submissions (6 Problems in Java)"
echo "================================================================"

if ! command -v git &> /dev/null; then
    echo "[-] Git is not installed. In Termux, run: pkg install git"
    exit 1
fi

echo "[*] Syncing with remote repository..."
git pull --rebase origin main || true

# [1/6] LC0010_RegularExpressionMatching.java
echo "[*] Processing [1/6]: LC0010 Regular Expression Matching..."
if [ -f "./LC0010_RegularExpressionMatching.java" ] && git ls-files --error-unmatch "./LC0010_RegularExpressionMatching.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0010_RegularExpressionMatching.java"; then
    echo "    [✓] LC0010_RegularExpressionMatching.java is already committed in git repository."
else
    cp "staging/day3/LC0010_RegularExpressionMatching.java" "./LC0010_RegularExpressionMatching.java"
    git add "LC0010_RegularExpressionMatching.java"
    git commit -m "feat(leetcode): solve LC0010 Regular Expression Matching in Java"
    echo "    [+] Committed [1/6]: LC0010 Regular Expression Matching"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [2/6] LC0044_WildcardMatching.java
echo "[*] Processing [2/6]: LC0044 Wildcard Matching..."
if [ -f "./LC0044_WildcardMatching.java" ] && git ls-files --error-unmatch "./LC0044_WildcardMatching.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0044_WildcardMatching.java"; then
    echo "    [✓] LC0044_WildcardMatching.java is already committed in git repository."
else
    cp "staging/day3/LC0044_WildcardMatching.java" "./LC0044_WildcardMatching.java"
    git add "LC0044_WildcardMatching.java"
    git commit -m "feat(leetcode): solve LC0044 Wildcard Matching in Java"
    echo "    [+] Committed [2/6]: LC0044 Wildcard Matching"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [3/6] LC0221_MaximalSquare.java
echo "[*] Processing [3/6]: LC0221 Maximal Square..."
if [ -f "./LC0221_MaximalSquare.java" ] && git ls-files --error-unmatch "./LC0221_MaximalSquare.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0221_MaximalSquare.java"; then
    echo "    [✓] LC0221_MaximalSquare.java is already committed in git repository."
else
    cp "staging/day3/LC0221_MaximalSquare.java" "./LC0221_MaximalSquare.java"
    git add "LC0221_MaximalSquare.java"
    git commit -m "feat(leetcode): solve LC0221 Maximal Square in Java"
    echo "    [+] Committed [3/6]: LC0221 Maximal Square"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [4/6] LC0494_TargetSum.java
echo "[*] Processing [4/6]: LC0494 Target Sum..."
if [ -f "./LC0494_TargetSum.java" ] && git ls-files --error-unmatch "./LC0494_TargetSum.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0494_TargetSum.java"; then
    echo "    [✓] LC0494_TargetSum.java is already committed in git repository."
else
    cp "staging/day3/LC0494_TargetSum.java" "./LC0494_TargetSum.java"
    git add "LC0494_TargetSum.java"
    git commit -m "feat(leetcode): solve LC0494 Target Sum in Java"
    echo "    [+] Committed [4/6]: LC0494 Target Sum"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [5/6] LC0746_MinCostClimbingStairs.java
echo "[*] Processing [5/6]: LC0746 Min Cost Climbing Stairs..."
if [ -f "./LC0746_MinCostClimbingStairs.java" ] && git ls-files --error-unmatch "./LC0746_MinCostClimbingStairs.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0746_MinCostClimbingStairs.java"; then
    echo "    [✓] LC0746_MinCostClimbingStairs.java is already committed in git repository."
else
    cp "staging/day3/LC0746_MinCostClimbingStairs.java" "./LC0746_MinCostClimbingStairs.java"
    git add "LC0746_MinCostClimbingStairs.java"
    git commit -m "feat(leetcode): solve LC0746 Min Cost Climbing Stairs in Java"
    echo "    [+] Committed [5/6]: LC0746 Min Cost Climbing Stairs"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [6/6] LC1143_LongestCommonSubsequence.java
echo "[*] Processing [6/6]: LC1143 Longest Common Subsequence..."
if [ -f "./LC1143_LongestCommonSubsequence.java" ] && git ls-files --error-unmatch "./LC1143_LongestCommonSubsequence.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC1143_LongestCommonSubsequence.java"; then
    echo "    [✓] LC1143_LongestCommonSubsequence.java is already committed in git repository."
else
    cp "staging/day3/LC1143_LongestCommonSubsequence.java" "./LC1143_LongestCommonSubsequence.java"
    git add "LC1143_LongestCommonSubsequence.java"
    git commit -m "feat(leetcode): solve LC1143 Longest Common Subsequence in Java"
    echo "    [+] Committed [6/6]: LC1143 Longest Common Subsequence"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

echo "================================================================"
echo "[*] Day 3 commits recorded! Pushing to GitHub..."
echo "================================================================"
git push origin main || git push

echo ""
echo "🎉 [SUCCESS] Day 3 complete! 6 contributions pushed to GitHub."
echo "================================================================"
