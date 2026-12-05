/**
 * Problem: 979. Distribute Coins in Binary Tree
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Postorder DFS sums edge flows abs(leftBalance) + abs(rightBalance) representing coins crossing each link.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0979_DistributeCoinsInBinaryTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private int moves = 0;

    public int distributeCoins(TreeNode root) {
        moves = 0;
        dfs(root);
        return moves;
    }

    private int dfs(TreeNode n) {
        if (n == null) return 0;
        int l = dfs(n.left), r = dfs(n.right);
        moves += Math.abs(l) + Math.abs(r);
        return n.val + l + r - 1;
    }

    public static void main(String[] args) {
        LC0979_DistributeCoinsInBinaryTree sol = new LC0979_DistributeCoinsInBinaryTree();
        TreeNode r = new TreeNode(3); r.left = new TreeNode(0); r.right = new TreeNode(0);
        System.out.println(sol.distributeCoins(r)); // 2
    }
}
