import java.util.*;

/**
 * Problem: 1260. Shift 2D Grid
 * Difficulty: Easy
 * Category: Array, Matrix, Simulation
 *
 * Algorithm:
 * Flatten 2D indices modulo M * N translating index idx -> (idx + k) % (M * N) directly.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC1260_Shift2DGrid {
    public List<List<Integer>> shiftGrid(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length, total = m * n;
        int[][] out = new int[m][n];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int np = (r * n + c + k) % total;
                out[np / n][np % n] = grid[r][c];
            }
        }
        List<List<Integer>> res = new ArrayList<>();
        for (int[] row : out) {
            List<Integer> list = new ArrayList<>();
            for (int v : row) list.add(v);
            res.add(list);
        }
        return res;
    }

    public static void main(String[] args) {
        LC1260_Shift2DGrid sol = new LC1260_Shift2DGrid();
        System.out.println(sol.shiftGrid(new int[][]{{1,2,3},{4,5,6},{7,8,9}}, 1));
    }
}
