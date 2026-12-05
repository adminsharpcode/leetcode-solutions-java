import java.util.*;

/**
 * Problem: 437. Path Sum III
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Prefix-sum frequency map along root-to-node DFS paths using long sums to prevent overflow.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0437_PathSumIII {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public int pathSum(TreeNode root, int targetSum) {
        Map<Long, Integer> pref = new HashMap<>();
        pref.put(0L, 1);
        return dfs(root, 0L, targetSum, pref);
    }

    private int dfs(TreeNode n, long cur, int target, Map<Long, Integer> pref) {
        if (n == null) return 0;
        cur += n.val;
        int count = pref.getOrDefault(cur - target, 0);
        pref.merge(cur, 1, Integer::sum);
        count += dfs(n.left, cur, target, pref) + dfs(n.right, cur, target, pref);
        pref.put(cur, pref.get(cur) - 1);
        return count;
    }

    public static void main(String[] args) {
        LC0437_PathSumIII sol = new LC0437_PathSumIII();
        TreeNode r = new TreeNode(10); r.left = new TreeNode(5); r.right = new TreeNode(-3);
        System.out.println(sol.pathSum(r, 7)); // 1 (10 + -3)
    }
}
