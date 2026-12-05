import java.util.*;

/**
 * Problem: 59. Spiral Matrix II
 * Difficulty: Medium
 * Category: Array, Matrix, Simulation
 *
 * Algorithm:
 * Layer-by-layer boundary traversal filling values 1..n^2 clockwise.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(1)
 */
public class LC0059_SpiralMatrixII {
    public int[][] generateMatrix(int n) {
        int[][] m = new int[n][n];
        int top = 0, bottom = n - 1, left = 0, right = n - 1, val = 1;
        while (top <= bottom && left <= right) {
            for (int c = left; c <= right; c++) m[top][c] = val++;
            top++;
            for (int r = top; r <= bottom; r++) m[r][right] = val++;
            right--;
            if (top <= bottom) {
                for (int c = right; c >= left; c--) m[bottom][c] = val++;
                bottom--;
            }
            if (left <= right) {
                for (int r = bottom; r >= top; r--) m[r][left] = val++;
                left++;
            }
        }
        return m;
    }

    public static void main(String[] args) {
        LC0059_SpiralMatrixII sol = new LC0059_SpiralMatrixII();
        System.out.println(Arrays.deepToString(sol.generateMatrix(3)));
    }
}
