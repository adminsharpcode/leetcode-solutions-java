/**
 * Problem: 583. Delete Operation for Two Strings
 * Difficulty: Medium
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Minimum deletions equals len1 + len2 - 2 * LCS(word1, word2).
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0583_DeleteOperationTwoStrings {
    public int minDistance(String word1, String word2) {
        int m = word1.length(), n = word2.length();
        int[][] dp = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++)
            for (int j = 1; j <= n; j++)
                dp[i][j] = (word1.charAt(i - 1) == word2.charAt(j - 1))
                    ? dp[i - 1][j - 1] + 1
                    : Math.max(dp[i - 1][j], dp[i][j - 1]);
        return m + n - 2 * dp[m][n];
    }

    public static void main(String[] args) {
        LC0583_DeleteOperationTwoStrings sol = new LC0583_DeleteOperationTwoStrings();
        System.out.println(sol.minDistance("sea", "eat")); // 2
    }
}
