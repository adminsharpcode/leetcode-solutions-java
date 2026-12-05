/**
 * Problem: 1043. Partition Array for Maximum Sum
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * 1D DP looking back up to k positions tracking running subarray maximum.
 *
 * Time Complexity: O(N * K)
 * Space Complexity: O(N)
 */
public class LC1043_PartitionArrayMaxSum {
    public int maxSumAfterPartitioning(int[] arr, int k) {
        int n = arr.length;
        int[] dp = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            int max = 0;
            for (int len = 1; len <= k && i - len >= 0; len++) {
                max = Math.max(max, arr[i - len]);
                dp[i] = Math.max(dp[i], dp[i - len] + max * len);
            }
        }
        return dp[n];
    }

    public static void main(String[] args) {
        LC1043_PartitionArrayMaxSum sol = new LC1043_PartitionArrayMaxSum();
        System.out.println(sol.maxSumAfterPartitioning(new int[]{1,15,7,9,2,5,10}, 3)); // 84
    }
}
