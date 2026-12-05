/**
 * Problem: 671. Second Minimum Node In a Binary Tree
 * Difficulty: Easy
 * Category: Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Since root.val is minimum, DFS searches branches matching root.val for smallest value strictly > root.val.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0671_SecondMinNodeInBinaryTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public int findSecondMinimumValue(TreeNode root) {
        long res = dfs(root, root.val);
        return res == Long.MAX_VALUE ? -1 : (int) res;
    }

    private long dfs(TreeNode n, int minVal) {
        if (n == null) return Long.MAX_VALUE;
        if (n.val > minVal) return n.val;
        return Math.min(dfs(n.left, minVal), dfs(n.right, minVal));
    }

    public static void main(String[] args) {
        LC0671_SecondMinNodeInBinaryTree sol = new LC0671_SecondMinNodeInBinaryTree();
        TreeNode r = new TreeNode(2); r.left = new TreeNode(2); r.right = new TreeNode(5);
        System.out.println(sol.findSecondMinimumValue(r)); // 5
    }
}
