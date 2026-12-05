/**
 * Problem: 633. Sum of Square Numbers
 * Difficulty: Medium
 * Category: Math, Two Pointers, Binary Search
 *
 * Algorithm:
 * Two pointers l = 0, r = floor(sqrt(c)) inward using long arithmetic comparing l^2 + r^2 against c.
 *
 * Time Complexity: O(sqrt C)
 * Space Complexity: O(1)
 */
public class LC0633_SumOfSquareNumbers {
    public boolean judgeSquareSum(int c) {
        long l = 0, r = (long) Math.sqrt(c);
        while (l <= r) {
            long sum = l * l + r * r;
            if (sum == c) return true;
            if (sum < c) l++; else r--;
        }
        return false;
    }

    public static void main(String[] args) {
        LC0633_SumOfSquareNumbers sol = new LC0633_SumOfSquareNumbers();
        System.out.println(sol.judgeSquareSum(5)); // true
    }
}
