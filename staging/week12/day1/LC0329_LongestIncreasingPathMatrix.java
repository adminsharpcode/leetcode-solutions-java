/**
 * Problem: 329. Longest Increasing Path in a Matrix
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Depth-First Search, Matrix, Memoization
 *
 * Algorithm:
 * Memoized DFS exploring strictly increasing 4-directional steps avoiding visited set overhead.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0329_LongestIncreasingPathMatrix {
    private static final int[][] DIRS = {{1,0},{-1,0},{0,1},{0,-1}};

    public int longestIncreasingPath(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length, best = 0;
        int[][] memo = new int[m][n];
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++) best = Math.max(best, dfs(matrix, r, c, memo));
        return best;
    }

    private int dfs(int[][] mat, int r, int c, int[][] memo) {
        if (memo[r][c] != 0) return memo[r][c];
        int max = 1;
        for (int[] d : DIRS) {
            int nr = r + d[0], nc = c + d[1];
            if (nr >= 0 && nr < mat.length && nc >= 0 && nc < mat[0].length && mat[nr][nc] > mat[r][c]) {
                max = Math.max(max, 1 + dfs(mat, nr, nc, memo));
            }
        }
        return memo[r][c] = max;
    }

    public static void main(String[] args) {
        LC0329_LongestIncreasingPathMatrix sol = new LC0329_LongestIncreasingPathMatrix();
        System.out.println(sol.longestIncreasingPath(new int[][]{{9,9,4},{6,6,8},{2,1,1}})); // 4
    }
}
