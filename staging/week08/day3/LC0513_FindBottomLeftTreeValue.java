import java.util.*;

/**
 * Problem: 513. Find Bottom Left Tree Value
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * Right-to-left BFS traversal terminates with the bottommost leftmost node processed last.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0513_FindBottomLeftTreeValue {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public int findBottomLeftValue(TreeNode root) {
        Queue<TreeNode> q = new LinkedList<>();
        q.offer(root);
        int last = root.val;
        while (!q.isEmpty()) {
            TreeNode n = q.poll();
            last = n.val;
            if (n.right != null) q.offer(n.right);
            if (n.left != null) q.offer(n.left);
        }
        return last;
    }

    public static void main(String[] args) {
        LC0513_FindBottomLeftTreeValue sol = new LC0513_FindBottomLeftTreeValue();
        TreeNode r = new TreeNode(2); r.left = new TreeNode(1); r.right = new TreeNode(3);
        System.out.println(sol.findBottomLeftValue(r)); // 1
    }
}
