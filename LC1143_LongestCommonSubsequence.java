/**
 * Problem: 1143. Longest Common Subsequence
 * Difficulty: Medium
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Classic 2D DP comparing characters of text1 and text2.
 * Match extends diagonal dp[i-1][j-1] + 1; mismatch takes max(dp[i-1][j], dp[i][j-1]).
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC1143_LongestCommonSubsequence {

    public int longestCommonSubsequence(String text1, String text2) {
        int m = text1.length(), n = text2.length();
        int[][] dp = new int[m + 1][n + 1];

        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (text1.charAt(i - 1) == text2.charAt(j - 1)) {
                    dp[i][j] = dp[i - 1][j - 1] + 1;
                } else {
                    dp[i][j] = Math.max(dp[i - 1][j], dp[i][j - 1]);
                }
            }
        }
        return dp[m][n];
    }

    public static void main(String[] args) {
        LC1143_LongestCommonSubsequence sol = new LC1143_LongestCommonSubsequence();
        System.out.println(sol.longestCommonSubsequence("abcde", "ace")); // 3
    }
}
