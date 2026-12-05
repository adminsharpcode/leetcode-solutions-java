/**
 * Problem: 201. Bitwise AND of Numbers Range
 * Difficulty: Medium
 * Category: Bit Manipulation
 *
 * Algorithm:
 * Bitwise AND of [left, right] equals their common binary prefix found by right-shifting until left == right.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0201_BitwiseANDNumbersRange {
    public int rangeBitwiseAnd(int left, int right) {
        int shifts = 0;
        while (left < right) { left >>= 1; right >>= 1; shifts++; }
        return left << shifts;
    }

    public static void main(String[] args) {
        LC0201_BitwiseANDNumbersRange sol = new LC0201_BitwiseANDNumbersRange();
        System.out.println(sol.rangeBitwiseAnd(5, 7)); // 4
    }
}
