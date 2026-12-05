/**
 * Problem: 342. Power of Four
 * Difficulty: Easy
 * Category: Math, Bit Manipulation, Recursion
 *
 * Algorithm:
 * Verify positive power of two (n & (n - 1)) == 0 with single set bit lying exclusively at an even bit mask 0x55555555.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0342_PowerOfFour {
    public boolean isPowerOfFour(int n) {
        return n > 0 && (n & (n - 1)) == 0 && (n & 0x55555555) != 0;
    }

    public static void main(String[] args) {
        LC0342_PowerOfFour sol = new LC0342_PowerOfFour();
        System.out.println(sol.isPowerOfFour(16)); // true
        System.out.println(sol.isPowerOfFour(8));  // false
    }
}
