/**
 * Problem: 1277. Count Square Submatrices with All Ones
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Matrix
 *
 * Algorithm:
 * Largest square side at (r, c) directly counts total all-ones squares anchored at bottom-right corner (r, c).
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(1)
 */
public class LC1277_CountSquareSubmatrices {
    public int countSquares(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length, total = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (matrix[r][c] == 1 && r > 0 && c > 0) {
                    matrix[r][c] += Math.min(matrix[r - 1][c - 1], Math.min(matrix[r - 1][c], matrix[r][c - 1]));
                }
                total += matrix[r][c];
            }
        }
        return total;
    }

    public static void main(String[] args) {
        LC1277_CountSquareSubmatrices sol = new LC1277_CountSquareSubmatrices();
        System.out.println(sol.countSquares(new int[][]{{0,1,1,1},{1,1,1,1},{0,1,1,1}})); // 15
    }
}
