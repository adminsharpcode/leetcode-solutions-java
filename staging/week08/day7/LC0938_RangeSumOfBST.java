/**
 * Problem: 938. Range Sum of BST
 * Difficulty: Easy
 * Category: Tree, Depth-First Search, Binary Search Tree
 *
 * Algorithm:
 * BST-pruned DFS skipping left branch below low and right branch above high.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0938_RangeSumOfBST {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public int rangeSumBST(TreeNode root, int low, int high) {
        if (root == null) return 0;
        if (root.val < low) return rangeSumBST(root.right, low, high);
        if (root.val > high) return rangeSumBST(root.left, low, high);
        return root.val + rangeSumBST(root.left, low, high) + rangeSumBST(root.right, low, high);
    }

    public static void main(String[] args) {
        LC0938_RangeSumOfBST sol = new LC0938_RangeSumOfBST();
        TreeNode r = new TreeNode(10); r.left = new TreeNode(5); r.right = new TreeNode(15);
        System.out.println(sol.rangeSumBST(r, 7, 15)); // 25
    }
}
