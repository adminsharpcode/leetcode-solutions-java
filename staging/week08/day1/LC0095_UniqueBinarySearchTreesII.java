import java.util.*;

/**
 * Problem: 95. Unique Binary Search Trees II
 * Difficulty: Medium
 * Category: Dynamic Programming, Backtracking, Tree, Binary Search Tree
 *
 * Algorithm:
 * Recursively pick each i in [lo..hi] as root and cross-product all left and right BST subtrees.
 *
 * Time Complexity: O(4^N)
 * Space Complexity: O(4^N)
 */
public class LC0095_UniqueBinarySearchTreesII {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public List<TreeNode> generateTrees(int n) {
        return build(1, n);
    }

    private List<TreeNode> build(int lo, int hi) {
        List<TreeNode> res = new ArrayList<>();
        if (lo > hi) { res.add(null); return res; }
        for (int i = lo; i <= hi; i++) {
            for (TreeNode l : build(lo, i - 1)) {
                for (TreeNode r : build(i + 1, hi)) {
                    TreeNode root = new TreeNode(i);
                    root.left = l; root.right = r;
                    res.add(root);
                }
            }
        }
        return res;
    }

    public static void main(String[] args) {
        LC0095_UniqueBinarySearchTreesII sol = new LC0095_UniqueBinarySearchTreesII();
        System.out.println(sol.generateTrees(3).size()); // 5
    }
}
