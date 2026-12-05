/**
 * Problem: 222. Count Complete Tree Nodes
 * Difficulty: Easy
 * Category: Binary Search, Tree, Binary Tree
 *
 * Algorithm:
 * Compare extreme left and right depths; full subtrees resolve directly via (1 << h) - 1 in O(log^2 N).
 *
 * Time Complexity: O(log^2 N)
 * Space Complexity: O(log N)
 */
public class LC0222_CountCompleteTreeNodes {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public int countNodes(TreeNode root) {
        if (root == null) return 0;
        int lh = leftDepth(root), rh = rightDepth(root);
        if (lh == rh) return (1 << lh) - 1;
        return 1 + countNodes(root.left) + countNodes(root.right);
    }

    private int leftDepth(TreeNode n) { return n == null ? 0 : 1 + leftDepth(n.left); }
    private int rightDepth(TreeNode n) { return n == null ? 0 : 1 + rightDepth(n.right); }

    public static void main(String[] args) {
        LC0222_CountCompleteTreeNodes sol = new LC0222_CountCompleteTreeNodes();
        TreeNode r = new TreeNode(1); r.left = new TreeNode(2); r.right = new TreeNode(3);
        System.out.println(sol.countNodes(r)); // 3
    }
}
