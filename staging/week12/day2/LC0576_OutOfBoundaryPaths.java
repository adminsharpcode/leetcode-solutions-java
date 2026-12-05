/**
 * Problem: 576. Out of Boundary Paths
 * Difficulty: Medium
 * Category: Dynamic Programming
 *
 * Algorithm:
 * Step-by-step 2D grid path count propagation accumulating exits outside [0..m) x [0..n).
 *
 * Time Complexity: O(K * M * N)
 * Space Complexity: O(M * N)
 */
public class LC0576_OutOfBoundaryPaths {
    public int findPaths(int m, int n, int maxMove, int startRow, int startColumn) {
        long mod = 1_000_000_007L, out = 0;
        long[][] dp = new long[m][n];
        dp[startRow][startColumn] = 1;
        int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
        for (int mv = 0; mv < maxMove; mv++) {
            long[][] next = new long[m][n];
            for (int r = 0; r < m; r++) {
                for (int c = 0; c < n; c++) {
                    if (dp[r][c] == 0) continue;
                    for (int[] d : dirs) {
                        int nr = r + d[0], nc = c + d[1];
                        if (nr < 0 || nr >= m || nc < 0 || nc >= n) out = (out + dp[r][c]) % mod;
                        else next[nr][nc] = (next[nr][nc] + dp[r][c]) % mod;
                    }
                }
            }
            dp = next;
        }
        return (int) out;
    }

    public static void main(String[] args) {
        LC0576_OutOfBoundaryPaths sol = new LC0576_OutOfBoundaryPaths();
        System.out.println(sol.findPaths(2, 2, 2, 0, 0)); // 6
    }
}
