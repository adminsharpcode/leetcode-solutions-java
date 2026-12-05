/**
 * Problem: 814. Binary Tree Pruning
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Postorder DFS trims both children before pruning zero-valued leaf subtrees bottom-up.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0814_BinaryTreePruning {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public TreeNode pruneTree(TreeNode root) {
        if (root == null) return null;
        root.left = pruneTree(root.left);
        root.right = pruneTree(root.right);
        return (root.val == 0 && root.left == null && root.right == null) ? null : root;
    }

    public static void main(String[] args) {
        LC0814_BinaryTreePruning sol = new LC0814_BinaryTreePruning();
        TreeNode r = new TreeNode(1); r.left = new TreeNode(0); r.right = new TreeNode(1);
        System.out.println(sol.pruneTree(r).left); // null
    }
}
