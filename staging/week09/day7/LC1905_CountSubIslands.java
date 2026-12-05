/**
 * Problem: 1905. Count Sub Islands
 * Difficulty: Medium
 * Category: Array, Depth-First Search, Breadth-First Search, Union Find, Matrix
 *
 * Algorithm:
 * Flood fill each grid2 island completely while verifying every traversed cell is land (1) in grid1.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC1905_CountSubIslands {
    public int countSubIslands(int[][] grid1, int[][] grid2) {
        int count = 0;
        for (int r = 0; r < grid2.length; r++) {
            for (int c = 0; c < grid2[0].length; c++) {
                if (grid2[r][c] == 1 && dfs(grid1, grid2, r, c)) count++;
            }
        }
        return count;
    }

    private boolean dfs(int[][] g1, int[][] g2, int r, int c) {
        if (r < 0 || r >= g2.length || c < 0 || c >= g2[0].length || g2[r][c] == 0) return true;
        g2[r][c] = 0;
        boolean ok = g1[r][c] == 1;
        ok &= dfs(g1, g2, r + 1, c);
        ok &= dfs(g1, g2, r - 1, c);
        ok &= dfs(g1, g2, r, c + 1);
        ok &= dfs(g1, g2, r, c - 1);
        return ok;
    }

    public static void main(String[] args) {
        LC1905_CountSubIslands sol = new LC1905_CountSubIslands();
        System.out.println(sol.countSubIslands(new int[][]{{1,1},{1,0}}, new int[][]{{1,1},{0,0}})); // 1
    }
}
