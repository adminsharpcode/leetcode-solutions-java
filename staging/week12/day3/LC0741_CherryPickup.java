import java.util.*;

/**
 * Problem: 741. Cherry Pickup
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Matrix
 *
 * Algorithm:
 * Two-person synchronized top-down DP tracking (r1, c1, r2) with c2 = r1 + c1 - r2 from (0,0) to (n-1,n-1).
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N^3)
 */
public class LC0741_CherryPickup {
    public int cherryPickup(int[][] grid) {
        int n = grid.length;
        int[][][] memo = new int[n][n][n];
        for (int[][] a : memo) for (int[] b : a) Arrays.fill(b, Integer.MIN_VALUE);
        return Math.max(0, dfs(grid, 0, 0, 0, memo));
    }

    private int dfs(int[][] g, int r1, int c1, int r2, int[][][] memo) {
        int n = g.length, c2 = r1 + c1 - r2;
        if (r1 >= n || c1 >= n || r2 >= n || c2 >= n || g[r1][c1] == -1 || g[r2][c2] == -1) return -999999;
        if (r1 == n - 1 && c1 == n - 1) return g[r1][c1];
        if (memo[r1][c1][r2] != Integer.MIN_VALUE) return memo[r1][c1][r2];
        int res = g[r1][c1] + (r1 == r2 ? 0 : g[r2][c2]);
        int bestNext = Math.max(Math.max(dfs(g, r1 + 1, c1, r2 + 1, memo), dfs(g, r1, c1 + 1, r2, memo)),
                                Math.max(dfs(g, r1 + 1, c1, r2, memo), dfs(g, r1, c1 + 1, r2 + 1, memo)));
        return memo[r1][c1][r2] = res + bestNext;
    }

    public static void main(String[] args) {
        LC0741_CherryPickup sol = new LC0741_CherryPickup();
        System.out.println(sol.cherryPickup(new int[][]{{0,1,-1},{1,0,-1},{1,1,1}})); // 5
    }
}
