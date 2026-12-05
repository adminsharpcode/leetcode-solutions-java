/**
 * Problem: 114. Flatten Binary Tree to Linked List
 * Difficulty: Medium
 * Category: Linked List, Stack, Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Morris-style O(1) space rewiring: connect rightmost node of left subtree to current right child, move left to right.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0114_FlattenBinaryTreeToLinkedList {

    public static class TreeNode {
        int val;
        TreeNode left, right;
        TreeNode(int v) { val = v; }
    }

    public void flatten(TreeNode root) {
        TreeNode cur = root;
        while (cur != null) {
            if (cur.left != null) {
                TreeNode prev = cur.left;
                while (prev.right != null) prev = prev.right;
                prev.right = cur.right;
                cur.right = cur.left;
                cur.left = null;
            }
            cur = cur.right;
        }
    }

    public static void main(String[] args) {
        LC0114_FlattenBinaryTreeToLinkedList sol = new LC0114_FlattenBinaryTreeToLinkedList();
        TreeNode root = new TreeNode(1);
        root.left = new TreeNode(2);
        root.right = new TreeNode(5);
        sol.flatten(root);
        System.out.println(root.val + " -> " + root.right.val + " -> " + root.right.right.val); // 1 -> 2 -> 5
    }
}
