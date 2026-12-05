import java.util.*;

/**
 * Problem: 94. Binary Tree Inorder Traversal
 * Difficulty: Easy
 * Category: Stack, Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Iterative explicit stack descending left spine before visiting node and moving to right subtree.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0094_BinaryTreeInorderTraversal {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public List<Integer> inorderTraversal(TreeNode root) {
        List<Integer> res = new ArrayList<>();
        Deque<TreeNode> st = new ArrayDeque<>();
        TreeNode cur = root;
        while (cur != null || !st.isEmpty()) {
            while (cur != null) { st.push(cur); cur = cur.left; }
            cur = st.pop();
            res.add(cur.val);
            cur = cur.right;
        }
        return res;
    }

    public static void main(String[] args) {
        LC0094_BinaryTreeInorderTraversal sol = new LC0094_BinaryTreeInorderTraversal();
        TreeNode r = new TreeNode(1); r.right = new TreeNode(2); r.right.left = new TreeNode(3);
        System.out.println(sol.inorderTraversal(r)); // [1, 3, 2]
    }
}
