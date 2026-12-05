/**
 * Problem: 1312. Minimum Insertion Steps to Make a String Palindrome
 * Difficulty: Hard
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Minimum insertions equals N - LPS(s) using interval palindrome subsequence DP.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC1312_MinInsertionsPalindrome {
    public int minInsertions(String s) {
        int n = s.length();
        int[][] dp = new int[n][n];
        for (int i = n - 1; i >= 0; i--) {
            dp[i][i] = 1;
            for (int j = i + 1; j < n; j++) {
                if (s.charAt(i) == s.charAt(j)) dp[i][j] = dp[i + 1][j - 1] + 2;
                else dp[i][j] = Math.max(dp[i + 1][j], dp[i][j - 1]);
            }
        }
        return n - dp[0][n - 1];
    }

    public static void main(String[] args) {
        LC1312_MinInsertionsPalindrome sol = new LC1312_MinInsertionsPalindrome();
        System.out.println(sol.minInsertions("mbadm")); // 2
    }
}
