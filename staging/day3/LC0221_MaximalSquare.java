/**
 * Problem: 221. Maximal Square
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Matrix
 *
 * Algorithm:
 * dp[i][j] = side length of largest all-'1' square ending at bottom-right (i-1, j-1).
 * Transition: dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]).
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0221_MaximalSquare {

    public int maximalSquare(char[][] matrix) {
        int m = matrix.length, n = matrix[0].length;
        int[][] dp = new int[m + 1][n + 1];
        int maxSide = 0;

        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (matrix[i - 1][j - 1] == '1') {
                    dp[i][j] = 1 + Math.min(dp[i - 1][j - 1], Math.min(dp[i - 1][j], dp[i][j - 1]));
                    maxSide = Math.max(maxSide, dp[i][j]);
                }
            }
        }
        return maxSide * maxSide;
    }

    public static void main(String[] args) {
        LC0221_MaximalSquare sol = new LC0221_MaximalSquare();
        char[][] mat = {
            {'1','0','1','0','0'},
            {'1','0','1','1','1'},
            {'1','1','1','1','1'},
            {'1','0','0','1','0'}
        };
        System.out.println(sol.maximalSquare(mat)); // 4
    }
}
