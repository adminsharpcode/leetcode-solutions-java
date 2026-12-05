#!/bin/bash
# =================================================================
# Day 6 LeetCode Submissions (6 Sequential Java Contributions)
# Compatible with Termux (Android) and standard Linux/macOS bash
# =================================================================
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "================================================================"
echo "🚀 Executing Day 6 Submissions (6 Problems in Java)"
echo "================================================================"

if ! command -v git &> /dev/null; then
    echo "[-] Git is not installed. In Termux, run: pkg install git"
    exit 1
fi

echo "[*] Syncing with remote repository..."
git pull --rebase origin main || true

# [1/6] LC0007_ReverseInteger.java
echo "[*] Processing [1/6]: LC0007 Reverse Integer..."
if [ -f "./LC0007_ReverseInteger.java" ] && git ls-files --error-unmatch "./LC0007_ReverseInteger.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0007_ReverseInteger.java"; then
    echo "    [✓] LC0007_ReverseInteger.java is already committed in git repository."
else
    cp "staging/day6/LC0007_ReverseInteger.java" "./LC0007_ReverseInteger.java"
    git add "LC0007_ReverseInteger.java"
    git commit -m "feat(leetcode): solve LC0007 Reverse Integer in Java"
    echo "    [+] Committed [1/6]: LC0007 Reverse Integer"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [2/6] LC0009_PalindromeNumber.java
echo "[*] Processing [2/6]: LC0009 Palindrome Number..."
if [ -f "./LC0009_PalindromeNumber.java" ] && git ls-files --error-unmatch "./LC0009_PalindromeNumber.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0009_PalindromeNumber.java"; then
    echo "    [✓] LC0009_PalindromeNumber.java is already committed in git repository."
else
    cp "staging/day6/LC0009_PalindromeNumber.java" "./LC0009_PalindromeNumber.java"
    git add "LC0009_PalindromeNumber.java"
    git commit -m "feat(leetcode): solve LC0009 Palindrome Number in Java"
    echo "    [+] Committed [2/6]: LC0009 Palindrome Number"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [3/6] LC0050_PowXN.java
echo "[*] Processing [3/6]: LC0050 Pow(x, n)..."
if [ -f "./LC0050_PowXN.java" ] && git ls-files --error-unmatch "./LC0050_PowXN.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0050_PowXN.java"; then
    echo "    [✓] LC0050_PowXN.java is already committed in git repository."
else
    cp "staging/day6/LC0050_PowXN.java" "./LC0050_PowXN.java"
    git add "LC0050_PowXN.java"
    git commit -m "feat(leetcode): solve LC0050 Pow(x, n) in Java"
    echo "    [+] Committed [3/6]: LC0050 Pow(x, n)"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [4/6] LC0204_CountPrimes.java
echo "[*] Processing [4/6]: LC0204 Count Primes..."
if [ -f "./LC0204_CountPrimes.java" ] && git ls-files --error-unmatch "./LC0204_CountPrimes.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0204_CountPrimes.java"; then
    echo "    [✓] LC0204_CountPrimes.java is already committed in git repository."
else
    cp "staging/day6/LC0204_CountPrimes.java" "./LC0204_CountPrimes.java"
    git add "LC0204_CountPrimes.java"
    git commit -m "feat(leetcode): solve LC0204 Count Primes in Java"
    echo "    [+] Committed [4/6]: LC0204 Count Primes"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [5/6] LC0525_ContiguousArray.java
echo "[*] Processing [5/6]: LC0525 Contiguous Array..."
if [ -f "./LC0525_ContiguousArray.java" ] && git ls-files --error-unmatch "./LC0525_ContiguousArray.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0525_ContiguousArray.java"; then
    echo "    [✓] LC0525_ContiguousArray.java is already committed in git repository."
else
    cp "staging/day6/LC0525_ContiguousArray.java" "./LC0525_ContiguousArray.java"
    git add "LC0525_ContiguousArray.java"
    git commit -m "feat(leetcode): solve LC0525 Contiguous Array in Java"
    echo "    [+] Committed [5/6]: LC0525 Contiguous Array"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [6/6] LC0560_SubarraySumEqualsK.java
echo "[*] Processing [6/6]: LC0560 Subarray Sum Equals K..."
if [ -f "./LC0560_SubarraySumEqualsK.java" ] && git ls-files --error-unmatch "./LC0560_SubarraySumEqualsK.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0560_SubarraySumEqualsK.java"; then
    echo "    [✓] LC0560_SubarraySumEqualsK.java is already committed in git repository."
else
    cp "staging/day6/LC0560_SubarraySumEqualsK.java" "./LC0560_SubarraySumEqualsK.java"
    git add "LC0560_SubarraySumEqualsK.java"
    git commit -m "feat(leetcode): solve LC0560 Subarray Sum Equals K in Java"
    echo "    [+] Committed [6/6]: LC0560 Subarray Sum Equals K"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

echo "================================================================"
echo "[*] Day 6 commits recorded! Pushing to GitHub..."
echo "================================================================"
git push origin main || git push

echo ""
echo "🎉 [SUCCESS] Day 6 complete! 6 contributions pushed to GitHub."
echo "================================================================"
