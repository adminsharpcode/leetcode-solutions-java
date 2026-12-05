/**
 * Problem: 516. Longest Palindromic Subsequence
 * Difficulty: Medium
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Bottom-up interval DP over substring [i..j] maximizing palindrome subsequence length.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0516_LongestPalindromicSubsequence {
    public int longestPalindromeSubseq(String s) {
        int n = s.length();
        int[][] dp = new int[n][n];
        for (int i = n - 1; i >= 0; i--) {
            dp[i][i] = 1;
            for (int j = i + 1; j < n; j++) {
                if (s.charAt(i) == s.charAt(j)) dp[i][j] = dp[i + 1][j - 1] + 2;
                else dp[i][j] = Math.max(dp[i + 1][j], dp[i][j - 1]);
            }
        }
        return dp[0][n - 1];
    }

    public static void main(String[] args) {
        LC0516_LongestPalindromicSubsequence sol = new LC0516_LongestPalindromicSubsequence();
        System.out.println(sol.longestPalindromeSubseq("bbbab")); // 4
    }
}
