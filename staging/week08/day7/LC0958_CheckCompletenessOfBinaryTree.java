import java.util.*;

/**
 * Problem: 958. Check Completeness of a Binary Tree
 * Difficulty: Medium
 * Category: Tree, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * BFS pushing null children; a complete binary tree must see no non-null node after encountering null.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0958_CheckCompletenessOfBinaryTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public boolean isCompleteTree(TreeNode root) {
        Queue<TreeNode> q = new LinkedList<>();
        q.offer(root);
        boolean seenNull = false;
        while (!q.isEmpty()) {
            TreeNode n = q.poll();
            if (n == null) seenNull = true;
            else {
                if (seenNull) return false;
                q.offer(n.left);
                q.offer(n.right);
            }
        }
        return true;
    }

    public static void main(String[] args) {
        LC0958_CheckCompletenessOfBinaryTree sol = new LC0958_CheckCompletenessOfBinaryTree();
        TreeNode r = new TreeNode(1); r.left = new TreeNode(2); r.right = new TreeNode(3);
        System.out.println(sol.isCompleteTree(r)); // true
    }
}
