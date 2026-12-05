/**
 * Problem: 1680. Concatenation of Consecutive Binary Numbers
 * Difficulty: Medium
 * Category: Math, Bit Manipulation, Simulation
 *
 * Algorithm:
 * Increment bit-width whenever i is a power of two and shift accumulator left by bitWidth before ORing i.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1680_ConcatConsecutiveBinaryNums {
    public int concatenatedBinary(int n) {
        long mod = 1_000_000_007L, res = 0;
        int bits = 0;
        for (int i = 1; i <= n; i++) {
            if ((i & (i - 1)) == 0) bits++;
            res = ((res << bits) | i) % mod;
        }
        return (int) res;
    }

    public static void main(String[] args) {
        LC1680_ConcatConsecutiveBinaryNums sol = new LC1680_ConcatConsecutiveBinaryNums();
        System.out.println(sol.concatenatedBinary(3)); // 27
    }
}
