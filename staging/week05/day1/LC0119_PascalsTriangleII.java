import java.util.*;

/**
 * Problem: 119. Pascal's Triangle II
 * Difficulty: Easy
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Update single row list in-place backward from right to left to avoid overwriting prior terms.
 *
 * Time Complexity: O(K^2)
 * Space Complexity: O(K)
 */
public class LC0119_PascalsTriangleII {
    public List<Integer> getRow(int rowIndex) {
        List<Integer> row = new ArrayList<>();
        row.add(1);
        for (int r = 1; r <= rowIndex; r++) {
            for (int c = r - 1; c >= 1; c--) {
                row.set(c, row.get(c) + row.get(c - 1));
            }
            row.add(1);
        }
        return row;
    }

    public static void main(String[] args) {
        LC0119_PascalsTriangleII sol = new LC0119_PascalsTriangleII();
        System.out.println(sol.getRow(4)); // [1, 4, 6, 4, 1]
    }
}
