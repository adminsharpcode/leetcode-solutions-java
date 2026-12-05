/**
 * Problem: 1137. N-th Tribonacci Number
 * Difficulty: Easy
 * Category: Math, Dynamic Programming, Memoization
 *
 * Algorithm:
 * Constant-space iterative rolling sum T(n) = T(n-1) + T(n-2) + T(n-3).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1137_NthTribonacciNumber {
    public int tribonacci(int n) {
        if (n == 0) return 0;
        if (n <= 2) return 1;
        int a = 0, b = 1, c = 1;
        for (int i = 3; i <= n; i++) { int d = a + b + c; a = b; b = c; c = d; }
        return c;
    }

    public static void main(String[] args) {
        LC1137_NthTribonacciNumber sol = new LC1137_NthTribonacciNumber();
        System.out.println(sol.tribonacci(25)); // 1389537
    }
}
