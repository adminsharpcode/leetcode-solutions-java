import java.util.*;

/**
 * Problem: 145. Binary Tree Postorder Traversal
 * Difficulty: Easy
 * Category: Stack, Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Reverse modified preorder (Root -> Right -> Left) using LinkedList.addFirst.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0145_BinaryTreePostorderTraversal {

    public static class TreeNode {
        int val;
        TreeNode left, right;
        TreeNode(int v) { val = v; }
    }

    public List<Integer> postorderTraversal(TreeNode root) {
        LinkedList<Integer> res = new LinkedList<>();
        if (root == null) return res;
        Deque<TreeNode> stack = new ArrayDeque<>();
        stack.push(root);

        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            res.addFirst(node.val);
            if (node.left != null) stack.push(node.left);
            if (node.right != null) stack.push(node.right);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0145_BinaryTreePostorderTraversal sol = new LC0145_BinaryTreePostorderTraversal();
        TreeNode root = new TreeNode(1);
        root.right = new TreeNode(2);
        root.right.left = new TreeNode(3);
        System.out.println(sol.postorderTraversal(root)); // [3, 2, 1]
    }
}
