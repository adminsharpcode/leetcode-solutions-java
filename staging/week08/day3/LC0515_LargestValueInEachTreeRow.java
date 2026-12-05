import java.util.*;

/**
 * Problem: 515. Find Largest Value in Each Tree Row
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * BFS queue computing level-wise maximum value per row.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0515_LargestValueInEachTreeRow {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public List<Integer> largestValues(TreeNode root) {
        List<Integer> res = new ArrayList<>();
        if (root == null) return res;
        Queue<TreeNode> q = new LinkedList<>();
        q.offer(root);
        while (!q.isEmpty()) {
            int sz = q.size(), max = Integer.MIN_VALUE;
            for (int i = 0; i < sz; i++) {
                TreeNode n = q.poll();
                max = Math.max(max, n.val);
                if (n.left != null) q.offer(n.left);
                if (n.right != null) q.offer(n.right);
            }
            res.add(max);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0515_LargestValueInEachTreeRow sol = new LC0515_LargestValueInEachTreeRow();
        TreeNode r = new TreeNode(1); r.left = new TreeNode(3); r.right = new TreeNode(2);
        System.out.println(sol.largestValues(r)); // [1, 3]
    }
}
