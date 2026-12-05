/**
 * Problem: 235. Lowest Common Ancestor of a Binary Search Tree
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Binary Search Tree, Binary Tree
 *
 * Algorithm:
 * Exploit BST ordering iteratively: descend left if both < root, right if both > root, else root is the split point.
 *
 * Time Complexity: O(H)
 * Space Complexity: O(1)
 */
public class LC0235_LowestCommonAncestorBST {

    public static class TreeNode {
        int val;
        TreeNode left, right;
        TreeNode(int v) { val = v; }
    }

    public TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
        TreeNode cur = root;
        while (cur != null) {
            if (p.val < cur.val && q.val < cur.val) cur = cur.left;
            else if (p.val > cur.val && q.val > cur.val) cur = cur.right;
            else return cur;
        }
        return null;
    }

    public static void main(String[] args) {
        LC0235_LowestCommonAncestorBST sol = new LC0235_LowestCommonAncestorBST();
        TreeNode root = new TreeNode(6);
        root.left = new TreeNode(2);
        root.right = new TreeNode(8);
        System.out.println("LCA: " + sol.lowestCommonAncestor(root, root.left, root.right).val); // 6
    }
}
