/**
 * Problem: 701. Insert into a Binary Search Tree
 * Difficulty: Medium
 * Category: Tree, Binary Search Tree, Binary Tree
 *
 * Algorithm:
 * Traverse down BST to null insertion leaf and attach new TreeNode.
 *
 * Time Complexity: O(H)
 * Space Complexity: O(H)
 */
public class LC0701_InsertIntoABST {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public TreeNode insertIntoBST(TreeNode root, int val) {
        if (root == null) return new TreeNode(val);
        if (val < root.val) root.left = insertIntoBST(root.left, val);
        else root.right = insertIntoBST(root.right, val);
        return root;
    }

    public static void main(String[] args) {
        LC0701_InsertIntoABST sol = new LC0701_InsertIntoABST();
        TreeNode r = new TreeNode(4);
        System.out.println(sol.insertIntoBST(r, 5).right.val); // 5
    }
}
