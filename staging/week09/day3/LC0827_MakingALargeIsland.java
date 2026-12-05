import java.util.*;

/**
 * Problem: 827. Making A Large Island
 * Difficulty: Hard
 * Category: Array, Depth-First Search, Breadth-First Search, Union Find, Matrix
 *
 * Algorithm:
 * Label every island with distinct ID >= 2 storing areas, then test flipping each 0 cell merging neighboring IDs.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0827_MakingALargeIsland {
    public int largestIsland(int[][] grid) {
        int n = grid.length, id = 2, best = 0;
        Map<Integer, Integer> area = new HashMap<>();
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 1) {
                    int sz = paint(grid, r, c, id);
                    area.put(id++, sz);
                    best = Math.max(best, sz);
                }
            }
        }
        int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 0) {
                    Set<Integer> neighbors = new HashSet<>();
                    for (int[] d : dirs) {
                        int nr = r + d[0], nc = c + d[1];
                        if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] > 1) neighbors.add(grid[nr][nc]);
                    }
                    int merged = 1;
                    for (int nid : neighbors) merged += area.get(nid);
                    best = Math.max(best, merged);
                }
            }
        }
        return best;
    }

    private int paint(int[][] g, int r, int c, int id) {
        if (r < 0 || r >= g.length || c < 0 || c >= g.length || g[r][c] != 1) return 0;
        g[r][c] = id;
        return 1 + paint(g, r + 1, c, id) + paint(g, r - 1, c, id) + paint(g, r, c + 1, id) + paint(g, r, c - 1, id);
    }

    public static void main(String[] args) {
        LC0827_MakingALargeIsland sol = new LC0827_MakingALargeIsland();
        System.out.println(sol.largestIsland(new int[][]{{1,0},{0,1}})); // 3
    }
}
