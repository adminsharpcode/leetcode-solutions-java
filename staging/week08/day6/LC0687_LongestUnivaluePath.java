/**
 * Problem: 687. Longest Univalue Path
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Postorder DFS computes unidirectional arm lengths matching parent value and updates max inverted-V sum.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0687_LongestUnivaluePath {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private int best = 0;

    public int longestUnivaluePath(TreeNode root) {
        best = 0;
        dfs(root);
        return best;
    }

    private int dfs(TreeNode n) {
        if (n == null) return 0;
        int l = dfs(n.left), r = dfs(n.right);
        int armL = (n.left != null && n.left.val == n.val) ? l + 1 : 0;
        int armR = (n.right != null && n.right.val == n.val) ? r + 1 : 0;
        best = Math.max(best, armL + armR);
        return Math.max(armL, armR);
    }

    public static void main(String[] args) {
        LC0687_LongestUnivaluePath sol = new LC0687_LongestUnivaluePath();
        TreeNode r = new TreeNode(5); r.left = new TreeNode(5); r.right = new TreeNode(5);
        System.out.println(sol.longestUnivaluePath(r)); // 2
    }
}
