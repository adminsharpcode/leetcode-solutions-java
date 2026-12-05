/**
 * Problem: 343. Integer Break
 * Difficulty: Medium
 * Category: Math, Dynamic Programming
 *
 * Algorithm:
 * Break into factors of 3 whenever remaining > 4 to maximize integer partition product.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0343_IntegerBreak {
    public int integerBreak(int n) {
        if (n <= 3) return n - 1;
        int prod = 1;
        while (n > 4) { prod *= 3; n -= 3; }
        return prod * n;
    }

    public static void main(String[] args) {
        LC0343_IntegerBreak sol = new LC0343_IntegerBreak();
        System.out.println(sol.integerBreak(10)); // 36
    }
}
