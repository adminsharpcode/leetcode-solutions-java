/**
 * Problem: 1448. Count Good Nodes in Binary Tree
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Breadth-First Search
 *
 * Algorithm:
 * Preorder DFS carries path maximum down recursively; increment count whenever node.val >= maxSoFar.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC1448_CountGoodNodesInBinaryTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public int goodNodes(TreeNode root) {
        return dfs(root, Integer.MIN_VALUE);
    }

    private int dfs(TreeNode n, int maxSoFar) {
        if (n == null) return 0;
        int good = (n.val >= maxSoFar) ? 1 : 0;
        int nextMax = Math.max(maxSoFar, n.val);
        return good + dfs(n.left, nextMax) + dfs(n.right, nextMax);
    }

    public static void main(String[] args) {
        LC1448_CountGoodNodesInBinaryTree sol = new LC1448_CountGoodNodesInBinaryTree();
        TreeNode r = new TreeNode(3); r.left = new TreeNode(1); r.right = new TreeNode(4);
        System.out.println(sol.goodNodes(r)); // 2
    }
}
