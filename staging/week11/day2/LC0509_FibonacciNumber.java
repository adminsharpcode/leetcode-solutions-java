/**
 * Problem: 509. Fibonacci Number
 * Difficulty: Easy
 * Category: Math, Dynamic Programming, Recursion, Memoization
 *
 * Algorithm:
 * Constant-space iterative Fibonacci transition F(n) = F(n - 1) + F(n - 2).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0509_FibonacciNumber {
    public int fib(int n) {
        if (n <= 1) return n;
        int a = 0, b = 1;
        for (int i = 2; i <= n; i++) { int c = a + b; a = b; b = c; }
        return b;
    }

    public static void main(String[] args) {
        LC0509_FibonacciNumber sol = new LC0509_FibonacciNumber();
        System.out.println(sol.fib(10)); // 55
    }
}
