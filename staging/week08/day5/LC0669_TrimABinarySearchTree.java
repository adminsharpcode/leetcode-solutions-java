/**
 * Problem: 669. Trim a Binary Search Tree
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Binary Search Tree
 *
 * Algorithm:
 * Prune out-of-range BST subtrees directly using BST ordering invariant.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0669_TrimABinarySearchTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public TreeNode trimBST(TreeNode root, int low, int high) {
        if (root == null) return null;
        if (root.val < low) return trimBST(root.right, low, high);
        if (root.val > high) return trimBST(root.left, low, high);
        root.left = trimBST(root.left, low, high);
        root.right = trimBST(root.right, low, high);
        return root;
    }

    public static void main(String[] args) {
        LC0669_TrimABinarySearchTree sol = new LC0669_TrimABinarySearchTree();
        TreeNode r = new TreeNode(1); r.left = new TreeNode(0); r.right = new TreeNode(2);
        System.out.println(sol.trimBST(r, 1, 2).left); // null
    }
}
