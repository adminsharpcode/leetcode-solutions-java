/**
 * Problem: 304. Range Sum Query 2D - Immutable
 * Difficulty: Medium
 * Category: Array, Design, Matrix, Prefix Sum
 *
 * Algorithm:
 * 2D inclusion-exclusion prefix sum table for constant-time rectangular region queries.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(M * N)
 */
public class LC0304_RangeSumQuery2D {
    private final int[][] pref;

    public LC0304_RangeSumQuery2D(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length;
        pref = new int[m + 1][n + 1];
        for (int r = 1; r <= m; r++) {
            for (int c = 1; c <= n; c++) {
                pref[r][c] = matrix[r - 1][c - 1] + pref[r - 1][c] + pref[r][c - 1] - pref[r - 1][c - 1];
            }
        }
    }

    public int sumRegion(int r1, int c1, int r2, int c2) {
        return pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1];
    }

    public static void main(String[] args) {
        LC0304_RangeSumQuery2D q = new LC0304_RangeSumQuery2D(new int[][]{{3,0,1},{5,6,3},{1,2,0}});
        System.out.println(q.sumRegion(1, 1, 2, 2)); // 11
    }
}
