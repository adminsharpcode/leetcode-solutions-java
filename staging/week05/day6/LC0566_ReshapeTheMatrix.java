import java.util.*;

/**
 * Problem: 566. Reshape the Matrix
 * Difficulty: Easy
 * Category: Array, Matrix, Simulation
 *
 * Algorithm:
 * Linear index mapping idx -> (idx / cols, idx % cols) across source and target dimensions.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(1)
 */
public class LC0566_ReshapeTheMatrix {
    public int[][] matrixReshape(int[][] mat, int r, int c) {
        int m = mat.length, n = mat[0].length;
        if (m * n != r * c) return mat;
        int[][] out = new int[r][c];
        for (int i = 0; i < m * n; i++) {
            out[i / c][i % c] = mat[i / n][i % n];
        }
        return out;
    }

    public static void main(String[] args) {
        LC0566_ReshapeTheMatrix sol = new LC0566_ReshapeTheMatrix();
        System.out.println(Arrays.deepToString(sol.matrixReshape(new int[][]{{1,2},{3,4}}, 1, 4)));
    }
}
