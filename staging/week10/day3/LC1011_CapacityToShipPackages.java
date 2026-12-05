/**
 * Problem: 1011. Capacity To Ship Packages Within D Days
 * Difficulty: Medium
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Binary search minimum vessel capacity between max(weights) and sum(weights) verified greedily.
 *
 * Time Complexity: O(N log S)
 * Space Complexity: O(1)
 */
public class LC1011_CapacityToShipPackages {
    public int shipWithinDays(int[] weights, int days) {
        int lo = 0, hi = 0;
        for (int w : weights) { lo = Math.max(lo, w); hi += w; }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int needed = 1, load = 0;
            for (int w : weights) {
                if (load + w > mid) { needed++; load = w; }
                else load += w;
            }
            if (needed <= days) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    public static void main(String[] args) {
        LC1011_CapacityToShipPackages sol = new LC1011_CapacityToShipPackages();
        System.out.println(sol.shipWithinDays(new int[]{1,2,3,4,5,6,7,8,9,10}, 5)); // 15
    }
}
