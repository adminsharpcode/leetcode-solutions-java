/**
 * Problem: 1254. Number of Closed Islands
 * Difficulty: Medium
 * Category: Array, Depth-First Search, Breadth-First Search, Union Find, Matrix
 *
 * Algorithm:
 * DFS each land cell returning false if component touches boundary, true if fully water-enclosed.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC1254_NumberOfClosedIslands {
    public int closedIsland(int[][] grid) {
        int m = grid.length, n = grid[0].length, count = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 0 && dfs(grid, r, c)) count++;
            }
        }
        return count;
    }

    private boolean dfs(int[][] g, int r, int c) {
        if (r < 0 || r >= g.length || c < 0 || c >= g[0].length) return false;
        if (g[r][c] == 1) return true;
        g[r][c] = 1;
        boolean a = dfs(g, r + 1, c), b = dfs(g, r - 1, c), x = dfs(g, r, c + 1), y = dfs(g, r, c - 1);
        return a && b && x && y;
    }

    public static void main(String[] args) {
        LC1254_NumberOfClosedIslands sol = new LC1254_NumberOfClosedIslands();
        System.out.println(sol.closedIsland(new int[][]{{1,1,1},{1,0,1},{1,1,1}})); // 1
    }
}
