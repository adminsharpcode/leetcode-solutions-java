import java.util.*;

/**
 * Problem: 987. Vertical Order Traversal of a Binary Tree
 * Difficulty: Hard
 * Category: Hash Table, Tree, Depth-First Search, Breadth-First Search
 *
 * Algorithm:
 * DFS collects (col, row, val) triples, sorts by (col, row, val), and buckets by column.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0987_VerticalOrderTraversal {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public List<List<Integer>> verticalTraversal(TreeNode root) {
        List<int[]> nodes = new ArrayList<>();
        dfs(root, 0, 0, nodes);
        nodes.sort((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : (a[1] != b[1] ? Integer.compare(a[1], b[1]) : Integer.compare(a[2], b[2])));
        List<List<Integer>> res = new ArrayList<>();
        int prevCol = Integer.MIN_VALUE;
        for (int[] n : nodes) {
            if (n[0] != prevCol) { res.add(new ArrayList<>()); prevCol = n[0]; }
            res.get(res.size() - 1).add(n[2]);
        }
        return res;
    }

    private void dfs(TreeNode n, int r, int c, List<int[]> nodes) {
        if (n == null) return;
        nodes.add(new int[]{c, r, n.val});
        dfs(n.left, r + 1, c - 1, nodes);
        dfs(n.right, r + 1, c + 1, nodes);
    }

    public static void main(String[] args) {
        LC0987_VerticalOrderTraversal sol = new LC0987_VerticalOrderTraversal();
        TreeNode r = new TreeNode(3); r.left = new TreeNode(9); r.right = new TreeNode(20);
        System.out.println(sol.verticalTraversal(r));
    }
}
