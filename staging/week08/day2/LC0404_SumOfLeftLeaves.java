/**
 * Problem: 404. Sum of Left Leaves
 * Difficulty: Easy
 * Category: Tree, Depth-First Search, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * DFS passing isLeft flag down to detect leaf nodes attached as left children.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0404_SumOfLeftLeaves {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public int sumOfLeftLeaves(TreeNode root) {
        return dfs(root, false);
    }

    private int dfs(TreeNode n, boolean isLeft) {
        if (n == null) return 0;
        if (n.left == null && n.right == null) return isLeft ? n.val : 0;
        return dfs(n.left, true) + dfs(n.right, false);
    }

    public static void main(String[] args) {
        LC0404_SumOfLeftLeaves sol = new LC0404_SumOfLeftLeaves();
        TreeNode r = new TreeNode(3); r.left = new TreeNode(9); r.right = new TreeNode(20);
        System.out.println(sol.sumOfLeftLeaves(r)); // 9
    }
}
