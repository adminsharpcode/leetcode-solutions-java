/**
 * Problem: 50. Pow(x, n)
 * Difficulty: Medium
 * Category: Math, Recursion
 *
 * Algorithm:
 * Iterative binary exponentiation using long exponent to handle Integer.MIN_VALUE safely.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0050_PowXN {

    public double myPow(double x, int n) {
        long exp = n;
        if (exp < 0) {
            x = 1.0 / x;
            exp = -exp;
        }
        double res = 1.0;
        while (exp > 0) {
            if ((exp & 1L) == 1L) res *= x;
            x *= x;
            exp >>= 1;
        }
        return res;
    }

    public static void main(String[] args) {
        LC0050_PowXN sol = new LC0050_PowXN();
        System.out.println(sol.myPow(2.0, 10)); // 1024.0
        System.out.println(sol.myPow(2.0, -2)); // 0.25
    }
}
