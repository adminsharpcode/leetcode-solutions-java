import java.util.*;

/**
 * Problem: 118. Pascal's Triangle
 * Difficulty: Easy
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Build row by row where interior entry equals sum of two elements directly above.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0118_PascalsTriangle {
    public List<List<Integer>> generate(int numRows) {
        List<List<Integer>> tri = new ArrayList<>();
        for (int r = 0; r < numRows; r++) {
            List<Integer> row = new ArrayList<>();
            for (int c = 0; c <= r; c++) {
                if (c == 0 || c == r) row.add(1);
                else row.add(tri.get(r - 1).get(c - 1) + tri.get(r - 1).get(c));
            }
            tri.add(row);
        }
        return tri;
    }

    public static void main(String[] args) {
        LC0118_PascalsTriangle sol = new LC0118_PascalsTriangle();
        System.out.println(sol.generate(5));
    }
}
