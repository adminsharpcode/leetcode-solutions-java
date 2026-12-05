import java.util.*;

/**
 * Problem: 89. Gray Code
 * Difficulty: Medium
 * Category: Math, Backtracking, Bit Manipulation
 *
 * Algorithm:
 * Direct binary-to-Gray conversion i ^ (i >> 1) for i in [0, 2^n - 1].
 *
 * Time Complexity: O(2^N)
 * Space Complexity: O(2^N)
 */
public class LC0089_GrayCode {
    public List<Integer> grayCode(int n) {
        List<Integer> res = new ArrayList<>();
        int total = 1 << n;
        for (int i = 0; i < total; i++) res.add(i ^ (i >> 1));
        return res;
    }

    public static void main(String[] args) {
        LC0089_GrayCode sol = new LC0089_GrayCode();
        System.out.println(sol.grayCode(2)); // [0, 1, 3, 2]
    }
}
