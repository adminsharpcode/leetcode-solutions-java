/**
 * Problem: 326. Power of Three
 * Difficulty: Easy
 * Category: Math, Recursion
 *
 * Algorithm:
 * Largest signed 32-bit power of three is 3^19 = 1162261467; check divisibility directly in O(1).
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0326_PowerOfThree {
    public boolean isPowerOfThree(int n) {
        return n > 0 && 1162261467 % n == 0;
    }

    public static void main(String[] args) {
        LC0326_PowerOfThree sol = new LC0326_PowerOfThree();
        System.out.println(sol.isPowerOfThree(27)); // true
        System.out.println(sol.isPowerOfThree(0));  // false
    }
}
