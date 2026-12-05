/**
 * Problem: 486. Predict the Winner
 * Difficulty: Medium
 * Category: Array, Math, Dynamic Programming, Recursion, Game Theory
 *
 * Algorithm:
 * Zero-sum interval DP storing maximum net score lead dp[i][j] achievable by active player over nums[i..j].
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0486_PredictTheWinner {
    public boolean predictTheWinner(int[] nums) {
        int n = nums.length;
        int[][] dp = new int[n][n];
        for (int i = n - 1; i >= 0; i--) {
            dp[i][i] = nums[i];
            for (int j = i + 1; j < n; j++) {
                dp[i][j] = Math.max(nums[i] - dp[i + 1][j], nums[j] - dp[i][j - 1]);
            }
        }
        return dp[0][n - 1] >= 0;
    }

    public static void main(String[] args) {
        LC0486_PredictTheWinner sol = new LC0486_PredictTheWinner();
        System.out.println(sol.predictTheWinner(new int[]{1, 5, 233, 7})); // true
    }
}
