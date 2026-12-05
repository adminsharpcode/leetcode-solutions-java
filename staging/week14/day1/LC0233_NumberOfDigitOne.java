/**
 * Problem: 233. Number of Digit One
 * Difficulty: Hard
 * Category: Math, Dynamic Programming, Recursion
 *
 * Algorithm:
 * Positional digit counting per power of ten factor = 10^k breaking number into higher, cur, and lower parts.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0233_NumberOfDigitOne {
    public int countDigitOne(int n) {
        long count = 0;
        for (long f = 1; f <= n; f *= 10) {
            long high = n / (f * 10), cur = (n / f) % 10, low = n % f;
            if (cur == 0) count += high * f;
            else if (cur == 1) count += high * f + low + 1;
            else count += (high + 1) * f;
        }
        return (int) count;
    }

    public static void main(String[] args) {
        LC0233_NumberOfDigitOne sol = new LC0233_NumberOfDigitOne();
        System.out.println(sol.countDigitOne(13)); // 6
    }
}
