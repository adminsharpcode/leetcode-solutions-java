/**
 * Problem: 99. Recover Binary Search Tree
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Binary Search Tree
 *
 * Algorithm:
 * Inorder DFS tracking predecessor finds the two inverted nodes where prev.val > cur.val and swaps values.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0099_RecoverBinarySearchTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private TreeNode first, second, prev;

    public void recoverTree(TreeNode root) {
        first = second = prev = null;
        inorder(root);
        int tmp = first.val; first.val = second.val; second.val = tmp;
    }

    private void inorder(TreeNode node) {
        if (node == null) return;
        inorder(node.left);
        if (prev != null && prev.val > node.val) {
            if (first == null) first = prev;
            second = node;
        }
        prev = node;
        inorder(node.right);
    }

    public static void main(String[] args) {
        LC0099_RecoverBinarySearchTree sol = new LC0099_RecoverBinarySearchTree();
        TreeNode r = new TreeNode(1); r.left = new TreeNode(3); r.left.right = new TreeNode(2);
        sol.recoverTree(r);
        System.out.println(r.val); // 3
    }
}
