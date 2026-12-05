#!/bin/bash
# =================================================================
# Day 1 LeetCode Submissions (6 Sequential Java Contributions)
# Compatible with Termux (Android) and standard Linux/macOS bash
# =================================================================
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "================================================================"
echo "🚀 Executing Day 1 Submissions (6 Problems in Java)"
echo "================================================================"

if ! command -v git &> /dev/null; then
    echo "[-] Git is not installed. In Termux, run: pkg install git"
    exit 1
fi

echo "[*] Syncing with remote repository..."
git pull --rebase origin main || true

# [1/6] LC0037_SudokuSolver.java
echo "[*] Processing [1/6]: LC0037 Sudoku Solver..."
if [ -f "./LC0037_SudokuSolver.java" ] && git ls-files --error-unmatch "./LC0037_SudokuSolver.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0037_SudokuSolver.java"; then
    echo "    [✓] LC0037_SudokuSolver.java is already committed in git repository."
else
    cp "staging/day1/LC0037_SudokuSolver.java" "./LC0037_SudokuSolver.java"
    git add "LC0037_SudokuSolver.java"
    git commit -m "feat(leetcode): solve LC0037 Sudoku Solver in Java"
    echo "    [+] Committed [1/6]: LC0037 Sudoku Solver"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [2/6] LC0047_PermutationsII.java
echo "[*] Processing [2/6]: LC0047 Permutations II..."
if [ -f "./LC0047_PermutationsII.java" ] && git ls-files --error-unmatch "./LC0047_PermutationsII.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0047_PermutationsII.java"; then
    echo "    [✓] LC0047_PermutationsII.java is already committed in git repository."
else
    cp "staging/day1/LC0047_PermutationsII.java" "./LC0047_PermutationsII.java"
    git add "LC0047_PermutationsII.java"
    git commit -m "feat(leetcode): solve LC0047 Permutations II in Java"
    echo "    [+] Committed [2/6]: LC0047 Permutations II"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [3/6] LC0051_NQueens.java
echo "[*] Processing [3/6]: LC0051 N-Queens..."
if [ -f "./LC0051_NQueens.java" ] && git ls-files --error-unmatch "./LC0051_NQueens.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0051_NQueens.java"; then
    echo "    [✓] LC0051_NQueens.java is already committed in git repository."
else
    cp "staging/day1/LC0051_NQueens.java" "./LC0051_NQueens.java"
    git add "LC0051_NQueens.java"
    git commit -m "feat(leetcode): solve LC0051 N-Queens in Java"
    echo "    [+] Committed [3/6]: LC0051 N-Queens"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [4/6] LC0052_NQueensII.java
echo "[*] Processing [4/6]: LC0052 N-Queens II..."
if [ -f "./LC0052_NQueensII.java" ] && git ls-files --error-unmatch "./LC0052_NQueensII.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0052_NQueensII.java"; then
    echo "    [✓] LC0052_NQueensII.java is already committed in git repository."
else
    cp "staging/day1/LC0052_NQueensII.java" "./LC0052_NQueensII.java"
    git add "LC0052_NQueensII.java"
    git commit -m "feat(leetcode): solve LC0052 N-Queens II in Java"
    echo "    [+] Committed [4/6]: LC0052 N-Queens II"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [5/6] LC0093_RestoreIPAddresses.java
echo "[*] Processing [5/6]: LC0093 Restore IP Addresses..."
if [ -f "./LC0093_RestoreIPAddresses.java" ] && git ls-files --error-unmatch "./LC0093_RestoreIPAddresses.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0093_RestoreIPAddresses.java"; then
    echo "    [✓] LC0093_RestoreIPAddresses.java is already committed in git repository."
else
    cp "staging/day1/LC0093_RestoreIPAddresses.java" "./LC0093_RestoreIPAddresses.java"
    git add "LC0093_RestoreIPAddresses.java"
    git commit -m "feat(leetcode): solve LC0093 Restore IP Addresses in Java"
    echo "    [+] Committed [5/6]: LC0093 Restore IP Addresses"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [6/6] LC0131_PalindromePartitioning.java
echo "[*] Processing [6/6]: LC0131 Palindrome Partitioning..."
if [ -f "./LC0131_PalindromePartitioning.java" ] && git ls-files --error-unmatch "./LC0131_PalindromePartitioning.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0131_PalindromePartitioning.java"; then
    echo "    [✓] LC0131_PalindromePartitioning.java is already committed in git repository."
else
    cp "staging/day1/LC0131_PalindromePartitioning.java" "./LC0131_PalindromePartitioning.java"
    git add "LC0131_PalindromePartitioning.java"
    git commit -m "feat(leetcode): solve LC0131 Palindrome Partitioning in Java"
    echo "    [+] Committed [6/6]: LC0131 Palindrome Partitioning"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

echo "================================================================"
echo "[*] Day 1 commits recorded! Pushing to GitHub..."
echo "================================================================"
git push origin main || git push

echo ""
echo "🎉 [SUCCESS] Day 1 complete! 6 contributions pushed to GitHub."
echo "================================================================"
