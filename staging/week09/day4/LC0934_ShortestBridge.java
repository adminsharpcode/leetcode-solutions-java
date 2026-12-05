import java.util.*;

/**
 * Problem: 934. Shortest Bridge
 * Difficulty: Medium
 * Category: Array, Depth-First Search, Breadth-First Search, Matrix
 *
 * Algorithm:
 * DFS labels first island as 2 while seeding BFS queue; multi-source BFS expands through water until hitting 1.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0934_ShortestBridge {
    public int shortestBridge(int[][] grid) {
        int n = grid.length;
        Queue<int[]> q = new LinkedList<>();
        boolean found = false;
        for (int r = 0; r < n && !found; r++) {
            for (int c = 0; c < n && !found; c++) {
                if (grid[r][c] == 1) { dfs(grid, r, c, q); found = true; }
            }
        }
        int steps = 0;
        int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                int[] cur = q.poll();
                for (int[] d : dirs) {
                    int nr = cur[0] + d[0], nc = cur[1] + d[1];
                    if (nr >= 0 && nr < n && nc >= 0 && nc < n) {
                        if (grid[nr][nc] == 1) return steps;
                        if (grid[nr][nc] == 0) { grid[nr][nc] = 2; q.offer(new int[]{nr, nc}); }
                    }
                }
            }
            steps++;
        }
        return steps;
    }

    private void dfs(int[][] g, int r, int c, Queue<int[]> q) {
        if (r < 0 || r >= g.length || c < 0 || c >= g.length || g[r][c] != 1) return;
        g[r][c] = 2; q.offer(new int[]{r, c});
        dfs(g, r + 1, c, q); dfs(g, r - 1, c, q); dfs(g, r, c + 1, q); dfs(g, r, c - 1, q);
    }

    public static void main(String[] args) {
        LC0934_ShortestBridge sol = new LC0934_ShortestBridge();
        System.out.println(sol.shortestBridge(new int[][]{{0,1},{1,0}})); // 1
    }
}
