/**
 * Problem: 337. House Robber III
 * Difficulty: Medium
 * Category: Dynamic Programming, Tree, Depth-First Search
 *
 * Algorithm:
 * Postorder tree DP returning int[]{skipCurrent, robCurrent} at every subtree root.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0337_HouseRobberIII {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public int rob(TreeNode root) {
        int[] res = dfs(root);
        return Math.max(res[0], res[1]);
    }

    private int[] dfs(TreeNode n) {
        if (n == null) return new int[]{0, 0};
        int[] l = dfs(n.left), r = dfs(n.right);
        int skip = Math.max(l[0], l[1]) + Math.max(r[0], r[1]);
        int take = n.val + l[0] + r[0];
        return new int[]{skip, take};
    }

    public static void main(String[] args) {
        LC0337_HouseRobberIII sol = new LC0337_HouseRobberIII();
        TreeNode r = new TreeNode(3); r.left = new TreeNode(2); r.right = new TreeNode(3);
        System.out.println(sol.rob(r)); // 5
    }
}
