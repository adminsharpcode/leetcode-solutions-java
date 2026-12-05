/**
 * Problem: 367. Valid Perfect Square
 * Difficulty: Easy
 * Category: Math, Binary Search
 *
 * Algorithm:
 * Binary search in [1, num/2 + 1] using long arithmetic to prevent square overflow.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0367_ValidPerfectSquare {
    public boolean isPerfectSquare(int num) {
        long lo = 1, hi = num;
        while (lo <= hi) {
            long mid = lo + (hi - lo) / 2;
            long sq = mid * mid;
            if (sq == num) return true;
            if (sq < num) lo = mid + 1;
            else hi = mid - 1;
        }
        return false;
    }

    public static void main(String[] args) {
        LC0367_ValidPerfectSquare sol = new LC0367_ValidPerfectSquare();
        System.out.println(sol.isPerfectSquare(16)); // true
        System.out.println(sol.isPerfectSquare(14)); // false
    }
}
