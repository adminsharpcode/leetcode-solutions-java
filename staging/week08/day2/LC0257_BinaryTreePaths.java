import java.util.*;

/**
 * Problem: 257. Binary Tree Paths
 * Difficulty: Easy
 * Category: String, Backtracking, Tree, Depth-First Search
 *
 * Algorithm:
 * Root-to-leaf DFS accumulating path prefix and appending leaf paths into result list.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0257_BinaryTreePaths {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public List<String> binaryTreePaths(TreeNode root) {
        List<String> res = new ArrayList<>();
        dfs(root, new StringBuilder(), res);
        return res;
    }

    private void dfs(TreeNode n, StringBuilder sb, List<String> res) {
        if (n == null) return;
        int len = sb.length();
        if (len > 0) sb.append("->");
        sb.append(n.val);
        if (n.left == null && n.right == null) res.add(sb.toString());
        else { dfs(n.left, sb, res); dfs(n.right, sb, res); }
        sb.setLength(len);
    }

    public static void main(String[] args) {
        LC0257_BinaryTreePaths sol = new LC0257_BinaryTreePaths();
        TreeNode r = new TreeNode(1); r.left = new TreeNode(2); r.right = new TreeNode(3);
        System.out.println(sol.binaryTreePaths(r));
    }
}
