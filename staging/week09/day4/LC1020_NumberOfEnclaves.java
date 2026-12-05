/**
 * Problem: 1020. Number of Enclaves
 * Difficulty: Medium
 * Category: Array, Depth-First Search, Breadth-First Search, Union Find, Matrix
 *
 * Algorithm:
 * Flood fill land cells reachable from all four borders to zero, then count remaining interior land cells.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC1020_NumberOfEnclaves {
    public int numEnclaves(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        for (int r = 0; r < m; r++) { dfs(grid, r, 0); dfs(grid, r, n - 1); }
        for (int c = 0; c < n; c++) { dfs(grid, 0, c); dfs(grid, m - 1, c); }
        int cnt = 0;
        for (int[] row : grid) for (int cell : row) cnt += cell;
        return cnt;
    }

    private void dfs(int[][] g, int r, int c) {
        if (r < 0 || r >= g.length || c < 0 || c >= g[0].length || g[r][c] == 0) return;
        g[r][c] = 0;
        dfs(g, r + 1, c); dfs(g, r - 1, c); dfs(g, r, c + 1); dfs(g, r, c - 1);
    }

    public static void main(String[] args) {
        LC1020_NumberOfEnclaves sol = new LC1020_NumberOfEnclaves();
        System.out.println(sol.numEnclaves(new int[][]{{0,0,0,0},{1,0,1,0},{0,1,1,0},{0,0,0,0}})); // 3
    }
}
