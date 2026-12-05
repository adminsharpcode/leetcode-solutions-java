/**
 * Problem: 688. Knight Probability in Chessboard
 * Difficulty: Medium
 * Category: Dynamic Programming
 *
 * Algorithm:
 * Propagate survival probability across 8 knight moves over k iterations inside an n x n board.
 *
 * Time Complexity: O(K * N^2)
 * Space Complexity: O(N^2)
 */
public class LC0688_KnightProbabilityChessboard {
    public double knightProbability(int n, int k, int row, int column) {
        double[][] dp = new double[n][n];
        dp[row][column] = 1.0;
        int[][] moves = {{-2,-1},{-2,1},{-1,-2},{-1,2},{1,-2},{1,2},{2,-1},{2,1}};
        for (int step = 0; step < k; step++) {
            double[][] next = new double[n][n];
            for (int r = 0; r < n; r++) {
                for (int c = 0; c < n; c++) {
                    if (dp[r][c] == 0) continue;
                    for (int[] m : moves) {
                        int nr = r + m[0], nc = c + m[1];
                        if (nr >= 0 && nr < n && nc >= 0 && nc < n) next[nr][nc] += dp[r][c] / 8.0;
                    }
                }
            }
            dp = next;
        }
        double ans = 0;
        for (double[] r : dp) for (double v : r) ans += v;
        return ans;
    }

    public static void main(String[] args) {
        LC0688_KnightProbabilityChessboard sol = new LC0688_KnightProbabilityChessboard();
        System.out.println(sol.knightProbability(3, 2, 0, 0)); // 0.0625
    }
}
