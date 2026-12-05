/**
 * Problem: 712. Minimum ASCII Delete Sum for Two Strings
 * Difficulty: Medium
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Edit-distance style 2D DP weighting each character deletion by its ASCII value.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0712_MinASCIIDeleteSum {
    public int minimumDeleteSum(String s1, String s2) {
        int m = s1.length(), n = s2.length();
        int[][] dp = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++) dp[i][0] = dp[i - 1][0] + s1.charAt(i - 1);
        for (int j = 1; j <= n; j++) dp[0][j] = dp[0][j - 1] + s2.charAt(j - 1);
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (s1.charAt(i - 1) == s2.charAt(j - 1)) dp[i][j] = dp[i - 1][j - 1];
                else dp[i][j] = Math.min(dp[i - 1][j] + s1.charAt(i - 1), dp[i][j - 1] + s2.charAt(j - 1));
            }
        }
        return dp[m][n];
    }

    public static void main(String[] args) {
        LC0712_MinASCIIDeleteSum sol = new LC0712_MinASCIIDeleteSum();
        System.out.println(sol.minimumDeleteSum("sea", "eat")); // 231
    }
}
