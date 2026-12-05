/**
 * Problem: 1289. Minimum Falling Path Sum II
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Matrix
 *
 * Algorithm:
 * Maintain previous row's smallest and second-smallest column totals so transitions across N columns stay O(N^2).
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(1)
 */
public class LC1289_MinFallingPathSumII {
    public int minFallingPathSum(int[][] grid) {
        int n = grid.length, min1 = 0, min2 = 0, col1 = -1;
        for (int r = 0; r < n; r++) {
            int nMin1 = Integer.MAX_VALUE, nMin2 = Integer.MAX_VALUE, nCol1 = -1;
            for (int c = 0; c < n; c++) {
                int val = grid[r][c] + (c == col1 ? min2 : min1);
                if (val < nMin1) { nMin2 = nMin1; nMin1 = val; nCol1 = c; }
                else if (val < nMin2) nMin2 = val;
            }
            min1 = nMin1; min2 = nMin2; col1 = nCol1;
        }
        return min1;
    }

    public static void main(String[] args) {
        LC1289_MinFallingPathSumII sol = new LC1289_MinFallingPathSumII();
        System.out.println(sol.minFallingPathSum(new int[][]{{1,2,3},{4,5,6},{7,8,9}})); // 13
    }
}
