import java.util.*;

/**
 * Problem: 144. Binary Tree Preorder Traversal
 * Difficulty: Easy
 * Category: Stack, Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Iterative explicit stack pushing right child before left child so left processes first.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0144_BinaryTreePreorderTraversal {

    public static class TreeNode {
        int val;
        TreeNode left, right;
        TreeNode(int v) { val = v; }
    }

    public List<Integer> preorderTraversal(TreeNode root) {
        List<Integer> res = new ArrayList<>();
        if (root == null) return res;
        Deque<TreeNode> stack = new ArrayDeque<>();
        stack.push(root);

        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            res.add(node.val);
            if (node.right != null) stack.push(node.right);
            if (node.left != null) stack.push(node.left);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0144_BinaryTreePreorderTraversal sol = new LC0144_BinaryTreePreorderTraversal();
        TreeNode root = new TreeNode(1);
        root.right = new TreeNode(2);
        root.right.left = new TreeNode(3);
        System.out.println(sol.preorderTraversal(root)); // [1, 2, 3]
    }
}
