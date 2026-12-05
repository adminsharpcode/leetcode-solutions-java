/**
 * Problem: 1000. Minimum Cost to Merge Stones
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Prefix Sum
 *
 * Algorithm:
 * Interval DP stepping k - 1 splits adding range sum whenever (j - i) % (k - 1) == 0.
 *
 * Time Complexity: O(N^3 / K)
 * Space Complexity: O(N^2)
 */
public class LC1000_MinimumCostToMergeStones {
    public int mergeStones(int[] stones, int k) {
        int n = stones.length;
        if ((n - 1) % (k - 1) != 0) return -1;
        int[] pref = new int[n + 1];
        for (int i = 0; i < n; i++) pref[i + 1] = pref[i] + stones[i];
        int[][] dp = new int[n][n];
        for (int len = k; len <= n; len++) {
            for (int i = 0; i + len <= n; i++) {
                int j = i + len - 1;
                dp[i][j] = Integer.MAX_VALUE;
                for (int m = i; m < j; m += k - 1) {
                    dp[i][j] = Math.min(dp[i][j], dp[i][m] + dp[m + 1][j]);
                }
                if ((j - i) % (k - 1) == 0) dp[i][j] += pref[j + 1] - pref[i];
            }
        }
        return dp[0][n - 1];
    }

    public static void main(String[] args) {
        LC1000_MinimumCostToMergeStones sol = new LC1000_MinimumCostToMergeStones();
        System.out.println(sol.mergeStones(new int[]{3,2,4,1}, 2)); // 20
    }
}
