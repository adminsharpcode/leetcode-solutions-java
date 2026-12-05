/**
 * Problem: 530. Minimum Absolute Difference in BST
 * Difficulty: Easy
 * Category: Tree, Depth-First Search, Binary Search Tree
 *
 * Algorithm:
 * Inorder BST traversal yields strictly sorted sequence; check consecutive node differences.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0530_MinAbsDifferenceInBST {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private Integer prev = null;
    private int minDiff = Integer.MAX_VALUE;

    public int getMinimumDifference(TreeNode root) {
        prev = null; minDiff = Integer.MAX_VALUE;
        inorder(root);
        return minDiff;
    }

    private void inorder(TreeNode n) {
        if (n == null) return;
        inorder(n.left);
        if (prev != null) minDiff = Math.min(minDiff, n.val - prev);
        prev = n.val;
        inorder(n.right);
    }

    public static void main(String[] args) {
        LC0530_MinAbsDifferenceInBST sol = new LC0530_MinAbsDifferenceInBST();
        TreeNode r = new TreeNode(4); r.left = new TreeNode(2); r.right = new TreeNode(6);
        System.out.println(sol.getMinimumDifference(r)); // 2
    }
}
