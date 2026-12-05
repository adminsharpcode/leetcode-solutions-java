/**
 * Problem: 312. Burst Balloons
 * Difficulty: Hard
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Interval DP choosing last balloon k to burst inside padded boundary (l, r) so subproblems stay independent.
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N^2)
 */
public class LC0312_BurstBalloons {
    public int maxCoins(int[] nums) {
        int n = nums.length;
        int[] a = new int[n + 2];
        a[0] = a[n + 1] = 1;
        System.arraycopy(nums, 0, a, 1, n);
        int[][] dp = new int[n + 2][n + 2];
        for (int len = 2; len < n + 2; len++) {
            for (int l = 0; l + len < n + 2; l++) {
                int r = l + len;
                for (int k = l + 1; k < r; k++) {
                    dp[l][r] = Math.max(dp[l][r], a[l] * a[k] * a[r] + dp[l][k] + dp[k][r]);
                }
            }
        }
        return dp[0][n + 1];
    }

    public static void main(String[] args) {
        LC0312_BurstBalloons sol = new LC0312_BurstBalloons();
        System.out.println(sol.maxCoins(new int[]{3, 1, 5, 8})); // 167
    }
}
