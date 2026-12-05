import java.util.*;

/**
 * Problem: 508. Most Frequent Subtree Sum
 * Difficulty: Medium
 * Category: Hash Table, Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Postorder DFS summing subtrees into frequency HashMap while tracking max frequency.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0508_MostFrequentSubtreeSum {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private int maxFreq = 0;

    public int[] findFrequentTreeSum(TreeNode root) {
        Map<Integer, Integer> freq = new HashMap<>();
        maxFreq = 0;
        dfs(root, freq);
        List<Integer> res = new ArrayList<>();
        for (Map.Entry<Integer, Integer> e : freq.entrySet()) {
            if (e.getValue() == maxFreq) res.add(e.getKey());
        }
        return res.stream().mapToInt(Integer::intValue).toArray();
    }

    private int dfs(TreeNode n, Map<Integer, Integer> freq) {
        if (n == null) return 0;
        int s = n.val + dfs(n.left, freq) + dfs(n.right, freq);
        int f = freq.merge(s, 1, Integer::sum);
        maxFreq = Math.max(maxFreq, f);
        return s;
    }

    public static void main(String[] args) {
        LC0508_MostFrequentSubtreeSum sol = new LC0508_MostFrequentSubtreeSum();
        TreeNode r = new TreeNode(5); r.left = new TreeNode(2); r.right = new TreeNode(-3);
        System.out.println(Arrays.toString(sol.findFrequentTreeSum(r)));
    }
}
