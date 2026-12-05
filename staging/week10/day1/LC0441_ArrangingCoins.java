/**
 * Problem: 441. Arranging Coins
 * Difficulty: Easy
 * Category: Math, Binary Search
 *
 * Algorithm:
 * Binary search largest k such that k * (k + 1) / 2 <= n using long to prevent overflow.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0441_ArrangingCoins {
    public int arrangeCoins(int n) {
        long lo = 0, hi = n;
        while (lo <= hi) {
            long mid = lo + (hi - lo) / 2;
            long coins = mid * (mid + 1) / 2;
            if (coins == n) return (int) mid;
            if (coins < n) lo = mid + 1;
            else hi = mid - 1;
        }
        return (int) hi;
    }

    public static void main(String[] args) {
        LC0441_ArrangingCoins sol = new LC0441_ArrangingCoins();
        System.out.println(sol.arrangeCoins(8)); // 3
    }
}
