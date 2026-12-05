/**
 * Problem: 931. Minimum Falling Path Sum
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Matrix
 *
 * Algorithm:
 * Bottom-up row-by-row DP choosing min of three upper-neighbor paths in-place.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(1)
 */
public class LC0931_MinimumFallingPathSum {
    public int minFallingPathSum(int[][] matrix) {
        int n = matrix.length;
        for (int r = 1; r < n; r++) {
            for (int c = 0; c < n; c++) {
                int best = matrix[r - 1][c];
                if (c > 0) best = Math.min(best, matrix[r - 1][c - 1]);
                if (c + 1 < n) best = Math.min(best, matrix[r - 1][c + 1]);
                matrix[r][c] += best;
            }
        }
        int ans = Integer.MAX_VALUE;
        for (int v : matrix[n - 1]) ans = Math.min(ans, v);
        return ans;
    }

    public static void main(String[] args) {
        LC0931_MinimumFallingPathSum sol = new LC0931_MinimumFallingPathSum();
        System.out.println(sol.minFallingPathSum(new int[][]{{2,1,3},{6,5,4},{7,8,9}})); // 13
    }
}
