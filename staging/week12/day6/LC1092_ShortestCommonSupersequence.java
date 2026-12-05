/**
 * Problem: 1092. Shortest Common Supersequence
 * Difficulty: Hard
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Compute LCS DP table first, then backtrack emitting shared LCS characters once and unshared prefixes sequentially.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC1092_ShortestCommonSupersequence {
    public String shortestCommonSupersequence(String str1, String str2) {
        int m = str1.length(), n = str2.length();
        int[][] dp = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++)
            for (int j = 1; j <= n; j++)
                dp[i][j] = (str1.charAt(i - 1) == str2.charAt(j - 1))
                    ? dp[i - 1][j - 1] + 1
                    : Math.max(dp[i - 1][j], dp[i][j - 1]);

        StringBuilder sb = new StringBuilder();
        int i = m, j = n;
        while (i > 0 && j > 0) {
            if (str1.charAt(i - 1) == str2.charAt(j - 1)) { sb.append(str1.charAt(i - 1)); i--; j--; }
            else if (dp[i - 1][j] > dp[i][j - 1]) sb.append(str1.charAt(--i));
            else sb.append(str2.charAt(--j));
        }
        while (i > 0) sb.append(str1.charAt(--i));
        while (j > 0) sb.append(str2.charAt(--j));
        return sb.reverse().toString();
    }

    public static void main(String[] args) {
        LC1092_ShortestCommonSupersequence sol = new LC1092_ShortestCommonSupersequence();
        System.out.println(sol.shortestCommonSupersequence("abac", "cab")); // cabac
    }
}
