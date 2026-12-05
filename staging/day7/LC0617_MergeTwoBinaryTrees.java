/**
 * Problem: 617. Merge Two Binary Trees
 * Difficulty: Easy
 * Category: Tree, Depth-First Search, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * Simultaneous recursive DFS returning non-null branch when one tree terminates early, summing values when both overlap.
 *
 * Time Complexity: O(minM_N)
 * Space Complexity: O(minH1_H2)
 */
public class LC0617_MergeTwoBinaryTrees {

    public static class TreeNode {
        int val;
        TreeNode left, right;
        TreeNode(int v) { val = v; }
    }

    public TreeNode mergeTrees(TreeNode root1, TreeNode root2) {
        if (root1 == null) return root2;
        if (root2 == null) return root1;
        TreeNode merged = new TreeNode(root1.val + root2.val);
        merged.left = mergeTrees(root1.left, root2.left);
        merged.right = mergeTrees(root1.right, root2.right);
        return merged;
    }

    public static void main(String[] args) {
        LC0617_MergeTwoBinaryTrees sol = new LC0617_MergeTwoBinaryTrees();
        TreeNode t1 = new TreeNode(1); t1.left = new TreeNode(3);
        TreeNode t2 = new TreeNode(2); t2.right = new TreeNode(3);
        TreeNode res = sol.mergeTrees(t1, t2);
        System.out.println("Merged root: " + res.val); // 3
    }
}
