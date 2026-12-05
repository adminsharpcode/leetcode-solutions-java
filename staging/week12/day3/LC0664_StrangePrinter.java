/**
 * Problem: 664. Strange Printer
 * Difficulty: Hard
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Interval DP minimizing turns over s[i..j]; merge print turn whenever s[i] == s[k].
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N^2)
 */
public class LC0664_StrangePrinter {
    public int strangePrinter(String s) {
        int n = s.length();
        int[][] dp = new int[n][n];
        for (int i = n - 1; i >= 0; i--) {
            dp[i][i] = 1;
            for (int j = i + 1; j < n; j++) {
                dp[i][j] = dp[i][j - 1] + 1;
                for (int k = i; k < j; k++) {
                    if (s.charAt(k) == s.charAt(j)) {
                        int left = dp[i][k], right = (k + 1 <= j - 1) ? dp[k + 1][j - 1] : 0;
                        dp[i][j] = Math.min(dp[i][j], left + right);
                    }
                }
            }
        }
        return dp[0][n - 1];
    }

    public static void main(String[] args) {
        LC0664_StrangePrinter sol = new LC0664_StrangePrinter();
        System.out.println(sol.strangePrinter("aba")); // 2
    }
}
