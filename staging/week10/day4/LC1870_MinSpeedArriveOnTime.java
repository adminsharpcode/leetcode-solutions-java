/**
 * Problem: 1870. Minimum Speed to Arrive on Time
 * Difficulty: Medium
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Binary search integer speed in [1, 10^7], rounding up intermediate segment times and keeping exact final float.
 *
 * Time Complexity: O(N log M)
 * Space Complexity: O(1)
 */
public class LC1870_MinSpeedArriveOnTime {
    public int minSpeedOnTime(int[] dist, double hour) {
        if (hour <= dist.length - 1) return -1;
        int lo = 1, hi = 10_000_000, ans = -1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            double total = 0;
            for (int i = 0; i < dist.length - 1; i++) total += (dist[i] + mid - 1) / mid;
            total += (double) dist[dist.length - 1] / mid;
            if (total <= hour) { ans = mid; hi = mid - 1; }
            else lo = mid + 1;
        }
        return ans;
    }

    public static void main(String[] args) {
        LC1870_MinSpeedArriveOnTime sol = new LC1870_MinSpeedArriveOnTime();
        System.out.println(sol.minSpeedOnTime(new int[]{1,3,2}, 2.7)); // 3
    }
}
