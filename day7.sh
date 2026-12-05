#!/bin/bash
# =================================================================
# Day 7 LeetCode Submissions (6 Sequential Java Contributions)
# Compatible with Termux (Android) and standard Linux/macOS bash
# =================================================================
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "================================================================"
echo "🚀 Executing Day 7 Submissions (6 Problems in Java)"
echo "================================================================"

if ! command -v git &> /dev/null; then
    echo "[-] Git is not installed. In Termux, run: pkg install git"
    exit 1
fi

echo "[*] Syncing with remote repository..."
git pull --rebase origin main || true

# [1/6] LC0114_FlattenBinaryTreeToLinkedList.java
echo "[*] Processing [1/6]: LC0114 Flatten Binary Tree to Linked List..."
if [ -f "./LC0114_FlattenBinaryTreeToLinkedList.java" ] && git ls-files --error-unmatch "./LC0114_FlattenBinaryTreeToLinkedList.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0114_FlattenBinaryTreeToLinkedList.java"; then
    echo "    [✓] LC0114_FlattenBinaryTreeToLinkedList.java is already committed in git repository."
else
    cp "staging/day7/LC0114_FlattenBinaryTreeToLinkedList.java" "./LC0114_FlattenBinaryTreeToLinkedList.java"
    git add "LC0114_FlattenBinaryTreeToLinkedList.java"
    git commit -m "feat(leetcode): solve LC0114 Flatten Binary Tree to Linked List in Java"
    echo "    [+] Committed [1/6]: LC0114 Flatten Binary Tree to Linked List"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [2/6] LC0116_PopulatingNextRightPointers.java
echo "[*] Processing [2/6]: LC0116 Populating Next Right Pointers in Each Node..."
if [ -f "./LC0116_PopulatingNextRightPointers.java" ] && git ls-files --error-unmatch "./LC0116_PopulatingNextRightPointers.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0116_PopulatingNextRightPointers.java"; then
    echo "    [✓] LC0116_PopulatingNextRightPointers.java is already committed in git repository."
else
    cp "staging/day7/LC0116_PopulatingNextRightPointers.java" "./LC0116_PopulatingNextRightPointers.java"
    git add "LC0116_PopulatingNextRightPointers.java"
    git commit -m "feat(leetcode): solve LC0116 Populating Next Right Pointers in Each Node in Java"
    echo "    [+] Committed [2/6]: LC0116 Populating Next Right Pointers in Each Node"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [3/6] LC0144_BinaryTreePreorderTraversal.java
echo "[*] Processing [3/6]: LC0144 Binary Tree Preorder Traversal..."
if [ -f "./LC0144_BinaryTreePreorderTraversal.java" ] && git ls-files --error-unmatch "./LC0144_BinaryTreePreorderTraversal.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0144_BinaryTreePreorderTraversal.java"; then
    echo "    [✓] LC0144_BinaryTreePreorderTraversal.java is already committed in git repository."
else
    cp "staging/day7/LC0144_BinaryTreePreorderTraversal.java" "./LC0144_BinaryTreePreorderTraversal.java"
    git add "LC0144_BinaryTreePreorderTraversal.java"
    git commit -m "feat(leetcode): solve LC0144 Binary Tree Preorder Traversal in Java"
    echo "    [+] Committed [3/6]: LC0144 Binary Tree Preorder Traversal"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [4/6] LC0145_BinaryTreePostorderTraversal.java
echo "[*] Processing [4/6]: LC0145 Binary Tree Postorder Traversal..."
if [ -f "./LC0145_BinaryTreePostorderTraversal.java" ] && git ls-files --error-unmatch "./LC0145_BinaryTreePostorderTraversal.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0145_BinaryTreePostorderTraversal.java"; then
    echo "    [✓] LC0145_BinaryTreePostorderTraversal.java is already committed in git repository."
else
    cp "staging/day7/LC0145_BinaryTreePostorderTraversal.java" "./LC0145_BinaryTreePostorderTraversal.java"
    git add "LC0145_BinaryTreePostorderTraversal.java"
    git commit -m "feat(leetcode): solve LC0145 Binary Tree Postorder Traversal in Java"
    echo "    [+] Committed [4/6]: LC0145 Binary Tree Postorder Traversal"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [5/6] LC0235_LowestCommonAncestorBST.java
echo "[*] Processing [5/6]: LC0235 Lowest Common Ancestor of a Binary Search Tree..."
if [ -f "./LC0235_LowestCommonAncestorBST.java" ] && git ls-files --error-unmatch "./LC0235_LowestCommonAncestorBST.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0235_LowestCommonAncestorBST.java"; then
    echo "    [✓] LC0235_LowestCommonAncestorBST.java is already committed in git repository."
else
    cp "staging/day7/LC0235_LowestCommonAncestorBST.java" "./LC0235_LowestCommonAncestorBST.java"
    git add "LC0235_LowestCommonAncestorBST.java"
    git commit -m "feat(leetcode): solve LC0235 Lowest Common Ancestor of a Binary Search Tree in Java"
    echo "    [+] Committed [5/6]: LC0235 Lowest Common Ancestor of a Binary Search Tree"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

# [6/6] LC0617_MergeTwoBinaryTrees.java
echo "[*] Processing [6/6]: LC0617 Merge Two Binary Trees..."
if [ -f "./LC0617_MergeTwoBinaryTrees.java" ] && git ls-files --error-unmatch "./LC0617_MergeTwoBinaryTrees.java" >/dev/null 2>&1 && git diff --quiet HEAD -- "./LC0617_MergeTwoBinaryTrees.java"; then
    echo "    [✓] LC0617_MergeTwoBinaryTrees.java is already committed in git repository."
else
    cp "staging/day7/LC0617_MergeTwoBinaryTrees.java" "./LC0617_MergeTwoBinaryTrees.java"
    git add "LC0617_MergeTwoBinaryTrees.java"
    git commit -m "feat(leetcode): solve LC0617 Merge Two Binary Trees in Java"
    echo "    [+] Committed [6/6]: LC0617 Merge Two Binary Trees"
    command -v sleep >/dev/null 2>&1 && sleep 2 || true
fi

echo "================================================================"
echo "[*] Day 7 commits recorded! Pushing to GitHub..."
echo "================================================================"
git push origin main || git push

echo ""
echo "🎉 [SUCCESS] Day 7 complete! 6 contributions pushed to GitHub."
echo "================================================================"
