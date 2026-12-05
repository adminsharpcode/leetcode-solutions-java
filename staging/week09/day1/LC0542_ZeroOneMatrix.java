import java.util.*;

/**
 * Problem: 542. 01 Matrix
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Multi-source BFS seeding all zero cells simultaneously and relaxing unvisited 1-cells outward.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0542_ZeroOneMatrix {
    public int[][] updateMatrix(int[][] mat) {
        int m = mat.length, n = mat[0].length;
        Queue<int[]> q = new LinkedList<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (mat[r][c] == 0) q.offer(new int[]{r, c});
                else mat[r][c] = -1;
            }
        }
        int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            for (int[] d : dirs) {
                int nr = cur[0] + d[0], nc = cur[1] + d[1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && mat[nr][nc] == -1) {
                    mat[nr][nc] = mat[cur[0]][cur[1]] + 1;
                    q.offer(new int[]{nr, nc});
                }
            }
        }
        return mat;
    }

    public static void main(String[] args) {
        LC0542_ZeroOneMatrix sol = new LC0542_ZeroOneMatrix();
        System.out.println(Arrays.deepToString(sol.updateMatrix(new int[][]{{0,0,0},{0,1,0},{1,1,1}})));
    }
}
