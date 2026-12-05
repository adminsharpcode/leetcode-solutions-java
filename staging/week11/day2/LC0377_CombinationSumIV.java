/**
 * Problem: 377. Combination Sum IV
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Unbounded ordered sum DP iterating outer loop over target 1..target and inner loop over nums.
 *
 * Time Complexity: O(N * T)
 * Space Complexity: O(T)
 */
public class LC0377_CombinationSumIV {
    public int combinationSum4(int[] nums, int target) {
        int[] dp = new int[target + 1];
        dp[0] = 1;
        for (int s = 1; s <= target; s++) {
            for (int n : nums) if (s >= n) dp[s] += dp[s - n];
        }
        return dp[target];
    }

    public static void main(String[] args) {
        LC0377_CombinationSumIV sol = new LC0377_CombinationSumIV();
        System.out.println(sol.combinationSum4(new int[]{1, 2, 3}, 4)); // 7
    }
}
