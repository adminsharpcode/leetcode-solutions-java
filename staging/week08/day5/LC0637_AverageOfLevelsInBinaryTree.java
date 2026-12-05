import java.util.*;

/**
 * Problem: 637. Average of Levels in Binary Tree
 * Difficulty: Easy
 * Category: Tree, Depth-First Search, Breadth-First Search
 *
 * Algorithm:
 * BFS level-order queue summing values as double to avoid int32 overflow and dividing by level width.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0637_AverageOfLevelsInBinaryTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public List<Double> averageOfLevels(TreeNode root) {
        List<Double> res = new ArrayList<>();
        Queue<TreeNode> q = new LinkedList<>();
        q.offer(root);
        while (!q.isEmpty()) {
            int sz = q.size(); double sum = 0;
            for (int i = 0; i < sz; i++) {
                TreeNode n = q.poll(); sum += n.val;
                if (n.left != null) q.offer(n.left);
                if (n.right != null) q.offer(n.right);
            }
            res.add(sum / sz);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0637_AverageOfLevelsInBinaryTree sol = new LC0637_AverageOfLevelsInBinaryTree();
        TreeNode r = new TreeNode(3); r.left = new TreeNode(9); r.right = new TreeNode(20);
        System.out.println(sol.averageOfLevels(r)); // [3.0, 14.5]
    }
}
