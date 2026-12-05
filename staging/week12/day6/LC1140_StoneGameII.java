/**
 * Problem: 1140. Stone Game II
 * Difficulty: Medium
 * Category: Array, Math, Dynamic Programming, Prefix Sum, Game Theory
 *
 * Algorithm:
 * Suffix-sum minimax DP dp[i][m] picking optimal x in [1, 2m] leaving opponent minimum subgame stones.
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N^2)
 */
public class LC1140_StoneGameII {
    public int stoneGameII(int[] piles) {
        int n = piles.length;
        int[] suffix = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) suffix[i] = suffix[i + 1] + piles[i];
        int[][] dp = new int[n][n + 1];
        for (int i = n - 1; i >= 0; i--) {
            for (int m = 1; m <= n; m++) {
                if (i + 2 * m >= n) dp[i][m] = suffix[i];
                else {
                    for (int x = 1; x <= 2 * m; x++) {
                        dp[i][m] = Math.max(dp[i][m], suffix[i] - dp[i + x][Math.min(n, Math.max(m, x))]);
                    }
                }
            }
        }
        return dp[0][1];
    }

    public static void main(String[] args) {
        LC1140_StoneGameII sol = new LC1140_StoneGameII();
        System.out.println(sol.stoneGameII(new int[]{2,7,9,4,4})); // 10
    }
}
