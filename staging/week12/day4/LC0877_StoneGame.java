/**
 * Problem: 877. Stone Game
 * Difficulty: Medium
 * Category: Array, Math, Dynamic Programming, Game Theory
 *
 * Algorithm:
 * Minimax interval DP proving Alice can always force parity dominance over odd/even piles.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0877_StoneGame {
    public boolean stoneGame(int[] piles) {
        int n = piles.length;
        int[][] dp = new int[n][n];
        for (int i = n - 1; i >= 0; i--) {
            dp[i][i] = piles[i];
            for (int j = i + 1; j < n; j++) {
                dp[i][j] = Math.max(piles[i] - dp[i + 1][j], piles[j] - dp[i][j - 1]);
            }
        }
        return dp[0][n - 1] > 0;
    }

    public static void main(String[] args) {
        LC0877_StoneGame sol = new LC0877_StoneGame();
        System.out.println(sol.stoneGame(new int[]{5, 3, 4, 5})); // true
    }
}
