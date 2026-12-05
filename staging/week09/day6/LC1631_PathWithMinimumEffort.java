import java.util.*;

/**
 * Problem: 1631. Path With Minimum Effort
 * Difficulty: Medium
 * Category: Array, Binary Search, Depth-First Search, Breadth-First Search, Heap
 *
 * Algorithm:
 * Dijkstra minimizing maximum absolute height delta along grid paths from (0,0) to (m-1,n-1).
 *
 * Time Complexity: O(M * N log MN)
 * Space Complexity: O(M * N)
 */
public class LC1631_PathWithMinimumEffort {
    public int minimumEffortPath(int[][] heights) {
        int m = heights.length, n = heights[0].length;
        int[][] effort = new int[m][n];
        for (int[] row : effort) Arrays.fill(row, Integer.MAX_VALUE);
        effort[0][0] = 0;
        PriorityQueue<int[]> pq = new PriorityQueue<>(Comparator.comparingInt(a -> a[0]));
        pq.offer(new int[]{0, 0, 0});
        int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
        while (!pq.isEmpty()) {
            int[] cur = pq.poll();
            int eff = cur[0], r = cur[1], c = cur[2];
            if (r == m - 1 && c == n - 1) return eff;
            if (eff > effort[r][c]) continue;
            for (int[] d : dirs) {
                int nr = r + d[0], nc = c + d[1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n) {
                    int nextEff = Math.max(eff, Math.abs(heights[r][c] - heights[nr][nc]));
                    if (nextEff < effort[nr][nc]) {
                        effort[nr][nc] = nextEff;
                        pq.offer(new int[]{nextEff, nr, nc});
                    }
                }
            }
        }
        return 0;
    }

    public static void main(String[] args) {
        LC1631_PathWithMinimumEffort sol = new LC1631_PathWithMinimumEffort();
        System.out.println(sol.minimumEffortPath(new int[][]{{1,2,2},{3,8,2},{5,3,5}})); // 2
    }
}
