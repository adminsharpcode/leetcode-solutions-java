import java.util.*;

/**
 * Problem: 1091. Shortest Path in Binary Matrix
 * Difficulty: Medium
 * Category: Array, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Standard unweighted 8-directional BFS from (0, 0) to (n-1, n-1) marking visited cells in-place.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC1091_ShortestPathBinaryMatrix {

    public int shortestPathBinaryMatrix(int[][] grid) {
        int n = grid.length;
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) return -1;
        if (n == 1) return 1;

        Queue<int[]> q = new LinkedList<>();
        q.offer(new int[]{0, 0});
        grid[0][0] = 1;
        int steps = 1;
        int[][] dirs = {{-1,-1},{-1,0},{-1,1},{0,-1},{0,1},{1,-1},{1,0},{1,1}};

        while (!q.isEmpty()) {
            int size = q.size();
            for (int i = 0; i < size; i++) {
                int[] cur = q.poll();
                if (cur[0] == n - 1 && cur[1] == n - 1) return steps;
                for (int[] d : dirs) {
                    int nr = cur[0] + d[0], nc = cur[1] + d[1];
                    if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] == 0) {
                        grid[nr][nc] = 1;
                        q.offer(new int[]{nr, nc});
                    }
                }
            }
            steps++;
        }
        return -1;
    }

    public static void main(String[] args) {
        LC1091_ShortestPathBinaryMatrix sol = new LC1091_ShortestPathBinaryMatrix();
        System.out.println(sol.shortestPathBinaryMatrix(new int[][]{{0,0,0},{1,1,0},{1,1,0}})); // 4
    }
}
