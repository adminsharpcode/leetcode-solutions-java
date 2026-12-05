import java.util.*;

/**
 * Problem: 417. Pacific Atlantic Water Flow
 * Difficulty: Medium
 * Category: Array, Depth-First Search, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Reverse uphill DFS from Pacific and Atlantic borders; collect coordinates reachable from both oceans.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0417_PacificAtlanticWaterFlow {
    public List<List<Integer>> pacificAtlantic(int[][] heights) {
        int m = heights.length, n = heights[0].length;
        boolean[][] pac = new boolean[m][n], atl = new boolean[m][n];
        for (int r = 0; r < m; r++) { dfs(heights, pac, r, 0, -1); dfs(heights, atl, r, n - 1, -1); }
        for (int c = 0; c < n; c++) { dfs(heights, pac, 0, c, -1); dfs(heights, atl, m - 1, c, -1); }
        List<List<Integer>> res = new ArrayList<>();
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++)
                if (pac[r][c] && atl[r][c]) res.add(Arrays.asList(r, c));
        return res;
    }

    private void dfs(int[][] h, boolean[][] vis, int r, int c, int prev) {
        if (r < 0 || r >= h.length || c < 0 || c >= h[0].length || vis[r][c] || h[r][c] < prev) return;
        vis[r][c] = true;
        dfs(h, vis, r + 1, c, h[r][c]); dfs(h, vis, r - 1, c, h[r][c]);
        dfs(h, vis, r, c + 1, h[r][c]); dfs(h, vis, r, c - 1, h[r][c]);
    }

    public static void main(String[] args) {
        LC0417_PacificAtlanticWaterFlow sol = new LC0417_PacificAtlanticWaterFlow();
        System.out.println(sol.pacificAtlantic(new int[][]{{1,2,2},{3,2,3},{2,4,5}}));
    }
}
