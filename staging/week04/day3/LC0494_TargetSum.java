/**
 * Problem: 494. Target Sum
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Backtracking
 *
 * Algorithm:
 * Partition array into positive subset P and negative subset N: P - N = target and P + N = sum.
 * Reduces to 0/1 Knapsack counting subsets summing to (sum + target) / 2.
 *
 * Time Complexity: O(N * Sum)
 * Space Complexity: O(Sum)
 */
public class LC0494_TargetSum {

    public int findTargetSumWays(int[] nums, int target) {
        int sum = 0;
        for (int n : nums) sum += n;
        if (Math.abs(target) > sum || (sum + target) % 2 != 0) return 0;

        int posTarget = (sum + target) / 2;
        int[] dp = new int[posTarget + 1];
        dp[0] = 1;

        for (int num : nums) {
            for (int s = posTarget; s >= num; s--) {
                dp[s] += dp[s - num];
            }
        }
        return dp[posTarget];
    }

    public static void main(String[] args) {
        LC0494_TargetSum sol = new LC0494_TargetSum();
        System.out.println(sol.findTargetSumWays(new int[]{1, 1, 1, 1, 1}, 3)); // 5
    }
}
