import java.util.*;

/**
 * Problem: 994. Rotting Oranges
 * Difficulty: Medium
 * Category: Array, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Multi-source BFS seeding all initially rotten oranges into the queue at t = 0.
 * Expand level by level rotting adjacent fresh oranges until queue empties.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0994_RottingOranges {

    public int orangesRotting(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        Queue<int[]> q = new LinkedList<>();
        int fresh = 0;

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (grid[i][j] == 2) q.offer(new int[]{i, j});
                else if (grid[i][j] == 1) fresh++;
            }
        }
        if (fresh == 0) return 0;

        int minutes = 0;
        int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
        while (!q.isEmpty() && fresh > 0) {
            minutes++;
            int size = q.size();
            for (int i = 0; i < size; i++) {
                int[] cell = q.poll();
                for (int[] d : dirs) {
                    int nr = cell[0] + d[0], nc = cell[1] + d[1];
                    if (nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] == 1) {
                        grid[nr][nc] = 2;
                        fresh--;
                        q.offer(new int[]{nr, nc});
                    }
                }
            }
        }
        return fresh == 0 ? minutes : -1;
    }

    public static void main(String[] args) {
        LC0994_RottingOranges sol = new LC0994_RottingOranges();
        System.out.println(sol.orangesRotting(new int[][]{{2,1,1},{1,1,0},{0,1,1}})); // 4
    }
}
