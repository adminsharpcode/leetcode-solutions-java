import java.util.*;

/**
 * Problem: 653. Two Sum IV - Input is a BST
 * Difficulty: Easy
 * Category: Hash Table, Two Pointers, Tree, Binary Search Tree
 *
 * Algorithm:
 * DFS traversing BST while checking complement (k - node.val) against a HashSet.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0653_TwoSumIVBST {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public boolean findTarget(TreeNode root, int k) {
        return dfs(root, k, new HashSet<>());
    }

    private boolean dfs(TreeNode n, int k, Set<Integer> seen) {
        if (n == null) return false;
        if (seen.contains(k - n.val)) return true;
        seen.add(n.val);
        return dfs(n.left, k, seen) || dfs(n.right, k, seen);
    }

    public static void main(String[] args) {
        LC0653_TwoSumIVBST sol = new LC0653_TwoSumIVBST();
        TreeNode r = new TreeNode(5); r.left = new TreeNode(3); r.right = new TreeNode(6);
        System.out.println(sol.findTarget(r, 9)); // true
    }
}
