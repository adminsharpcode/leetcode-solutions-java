/**
 * Problem: 700. Search in a Binary Search Tree
 * Difficulty: Easy
 * Category: Tree, Binary Search Tree, Binary Tree
 *
 * Algorithm:
 * Iterative BST descent choosing left or right child in O(1) space.
 *
 * Time Complexity: O(H)
 * Space Complexity: O(1)
 */
public class LC0700_SearchInABST {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public TreeNode searchBST(TreeNode root, int val) {
        while (root != null && root.val != val) {
            root = (val < root.val) ? root.left : root.right;
        }
        return root;
    }

    public static void main(String[] args) {
        LC0700_SearchInABST sol = new LC0700_SearchInABST();
        TreeNode r = new TreeNode(4); r.left = new TreeNode(2); r.right = new TreeNode(7);
        System.out.println(sol.searchBST(r, 2).val); // 2
    }
}
