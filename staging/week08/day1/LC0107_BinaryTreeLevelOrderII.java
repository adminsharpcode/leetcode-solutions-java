import java.util.*;

/**
 * Problem: 107. Binary Tree Level Order Traversal II
 * Difficulty: Medium
 * Category: Tree, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * Standard BFS level-order queue prepending each finished level to LinkedList for bottom-up output.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0107_BinaryTreeLevelOrderII {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public List<List<Integer>> levelOrderBottom(TreeNode root) {
        LinkedList<List<Integer>> res = new LinkedList<>();
        if (root == null) return res;
        Queue<TreeNode> q = new LinkedList<>();
        q.offer(root);
        while (!q.isEmpty()) {
            int sz = q.size();
            List<Integer> lvl = new ArrayList<>();
            for (int i = 0; i < sz; i++) {
                TreeNode n = q.poll(); lvl.add(n.val);
                if (n.left != null) q.offer(n.left);
                if (n.right != null) q.offer(n.right);
            }
            res.addFirst(lvl);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0107_BinaryTreeLevelOrderII sol = new LC0107_BinaryTreeLevelOrderII();
        TreeNode r = new TreeNode(3); r.left = new TreeNode(9); r.right = new TreeNode(20);
        System.out.println(sol.levelOrderBottom(r));
    }
}
