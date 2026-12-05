/**
 * Problem: 695. Max Area of Island
 * Difficulty: Medium
 * Category: Array, Depth-First Search, Breadth-First Search, Union Find, Matrix
 *
 * Algorithm:
 * Sink visited land cells to 0 via DFS flood fill while summing component cell count.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0695_MaxAreaOfIsland {
    public int maxAreaOfIsland(int[][] grid) {
        int best = 0;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] == 1) best = Math.max(best, dfs(grid, r, c));
            }
        }
        return best;
    }

    private int dfs(int[][] g, int r, int c) {
        if (r < 0 || r >= g.length || c < 0 || c >= g[0].length || g[r][c] == 0) return 0;
        g[r][c] = 0;
        return 1 + dfs(g, r + 1, c) + dfs(g, r - 1, c) + dfs(g, r, c + 1) + dfs(g, r, c - 1);
    }

    public static void main(String[] args) {
        LC0695_MaxAreaOfIsland sol = new LC0695_MaxAreaOfIsland();
        System.out.println(sol.maxAreaOfIsland(new int[][]{{1,1,0},{1,0,0},{0,0,1}})); // 3
    }
}
