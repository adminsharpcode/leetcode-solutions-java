/**
 * Problem: 1039. Minimum Score Triangulation of Polygon
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Interval DP choosing apex vertex k between polygon base (i, j) minimizing triangle score sums.
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N^2)
 */
public class LC1039_MinScoreTriangulationPolygon {
    public int minScoreTriangulation(int[] values) {
        int n = values.length;
        int[][] dp = new int[n][n];
        for (int len = 3; len <= n; len++) {
            for (int i = 0; i + len - 1 < n; i++) {
                int j = i + len - 1;
                dp[i][j] = Integer.MAX_VALUE;
                for (int k = i + 1; k < j; k++) {
                    dp[i][j] = Math.min(dp[i][j], dp[i][k] + dp[k][j] + values[i] * values[k] * values[j]);
                }
            }
        }
        return dp[0][n - 1];
    }

    public static void main(String[] args) {
        LC1039_MinScoreTriangulationPolygon sol = new LC1039_MinScoreTriangulationPolygon();
        System.out.println(sol.minScoreTriangulation(new int[]{1, 2, 3})); // 6
    }
}
