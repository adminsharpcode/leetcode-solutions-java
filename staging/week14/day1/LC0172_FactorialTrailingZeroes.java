/**
 * Problem: 172. Factorial Trailing Zeroes
 * Difficulty: Medium
 * Category: Math
 *
 * Algorithm:
 * Count prime factor 5 multiplicity in n! by summing floor(n / 5^k) iteratively.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0172_FactorialTrailingZeroes {
    public int trailingZeroes(int n) {
        int zeros = 0;
        while (n > 0) { n /= 5; zeros += n; }
        return zeros;
    }

    public static void main(String[] args) {
        LC0172_FactorialTrailingZeroes sol = new LC0172_FactorialTrailingZeroes();
        System.out.println(sol.trailingZeroes(25)); // 6
    }
}
