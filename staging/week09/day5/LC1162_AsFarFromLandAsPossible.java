import java.util.*;

/**
 * Problem: 1162. As Far from Land as Possible
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Multi-source BFS seeding all land cells simultaneously and tracking wave distance to deepest water cell.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC1162_AsFarFromLandAsPossible {
    public int maxDistance(int[][] grid) {
        int n = grid.length;
        Queue<int[]> q = new LinkedList<>();
        for (int r = 0; r < n; r++)
            for (int c = 0; c < n; c++) if (grid[r][c] == 1) q.offer(new int[]{r, c});
        if (q.isEmpty() || q.size() == n * n) return -1;
        int dist = -1;
        int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
        while (!q.isEmpty()) {
            dist++;
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                int[] cur = q.poll();
                for (int[] d : dirs) {
                    int nr = cur[0] + d[0], nc = cur[1] + d[1];
                    if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] == 0) {
                        grid[nr][nc] = 1; q.offer(new int[]{nr, nc});
                    }
                }
            }
        }
        return dist;
    }

    public static void main(String[] args) {
        LC1162_AsFarFromLandAsPossible sol = new LC1162_AsFarFromLandAsPossible();
        System.out.println(sol.maxDistance(new int[][]{{1,0,1},{0,0,0},{1,0,1}})); // 2
    }
}
