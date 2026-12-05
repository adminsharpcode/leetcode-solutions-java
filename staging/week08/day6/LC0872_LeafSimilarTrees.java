import java.util.*;

/**
 * Problem: 872. Leaf-Similar Trees
 * Difficulty: Easy
 * Category: Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Collect left-to-right leaf value lists via DFS for both trees and compare list equality.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(N + M)
 */
public class LC0872_LeafSimilarTrees {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public boolean leafSimilar(TreeNode root1, TreeNode root2) {
        List<Integer> l1 = new ArrayList<>(), l2 = new ArrayList<>();
        collect(root1, l1);
        collect(root2, l2);
        return l1.equals(l2);
    }

    private void collect(TreeNode n, List<Integer> list) {
        if (n == null) return;
        if (n.left == null && n.right == null) list.add(n.val);
        collect(n.left, list);
        collect(n.right, list);
    }

    public static void main(String[] args) {
        LC0872_LeafSimilarTrees sol = new LC0872_LeafSimilarTrees();
        TreeNode t1 = new TreeNode(1); t1.left = new TreeNode(2);
        TreeNode t2 = new TreeNode(3); t2.right = new TreeNode(2);
        System.out.println(sol.leafSimilar(t1, t2)); // true
    }
}
