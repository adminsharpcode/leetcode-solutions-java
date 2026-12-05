import java.util.*;

/**
 * Problem: 593. Valid Square
 * Difficulty: Medium
 * Category: Math, Geometry
 *
 * Algorithm:
 * Compute all 6 pairwise squared distances and sort: valid square requires 4 equal positive sides and 2 equal diagonals.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0593_ValidSquare {
    public boolean validSquare(int[] p1, int[] p2, int[] p3, int[] p4) {
        int[][] pts = {p1, p2, p3, p4};
        int[] d = new int[6];
        int k = 0;
        for (int i = 0; i < 4; i++)
            for (int j = i + 1; j < 4; j++)
                d[k++] = (pts[i][0] - pts[j][0]) * (pts[i][0] - pts[j][0]) + (pts[i][1] - pts[j][1]) * (pts[i][1] - pts[j][1]);
        Arrays.sort(d);
        return d[0] > 0 && d[0] == d[3] && d[4] == d[5] && d[4] == 2 * d[0];
    }

    public static void main(String[] args) {
        LC0593_ValidSquare sol = new LC0593_ValidSquare();
        System.out.println(sol.validSquare(new int[]{0,0}, new int[]{1,1}, new int[]{1,0}, new int[]{0,1})); // true
    }
}
