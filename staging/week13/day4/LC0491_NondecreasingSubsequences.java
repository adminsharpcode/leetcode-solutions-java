import java.util.*;

/**
 * Problem: 491. Non-decreasing Subsequences
 * Difficulty: Medium
 * Category: Array, Hash Table, Backtracking, Bit Manipulation
 *
 * Algorithm:
 * DFS backtracking enforcing non-decreasing order and local level HashSet deduplication.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(N)
 */
public class LC0491_NondecreasingSubsequences {
    public List<List<Integer>> findSubsequences(int[] nums) {
        List<List<Integer>> res = new ArrayList<>();
        dfs(nums, 0, new ArrayList<>(), res);
        return res;
    }

    private void dfs(int[] nums, int start, List<Integer> cur, List<List<Integer>> res) {
        if (cur.size() >= 2) res.add(new ArrayList<>(cur));
        Set<Integer> used = new HashSet<>();
        for (int i = start; i < nums.length; i++) {
            if ((!cur.isEmpty() && nums[i] < cur.get(cur.size() - 1)) || !used.add(nums[i])) continue;
            cur.add(nums[i]);
            dfs(nums, i + 1, cur, res);
            cur.remove(cur.size() - 1);
        }
    }

    public static void main(String[] args) {
        LC0491_NondecreasingSubsequences sol = new LC0491_NondecreasingSubsequences();
        System.out.println(sol.findSubsequences(new int[]{4, 6, 7, 7}).size()); // 8
    }
}
