/**
 * Problem: 1482. Minimum Number of Days to Make m Bouquets
 * Difficulty: Medium
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Binary search minimum bloom day checking whether m adjacent runs of size k are ready.
 *
 * Time Complexity: O(N log D)
 * Space Complexity: O(1)
 */
public class LC1482_MinDaysMakeMBouquets {
    public int minDays(int[] bloomDay, int m, int k) {
        if ((long) m * k > bloomDay.length) return -1;
        int lo = Integer.MAX_VALUE, hi = 0;
        for (int d : bloomDay) { lo = Math.min(lo, d); hi = Math.max(hi, d); }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int bouquets = 0, streak = 0;
            for (int d : bloomDay) {
                if (d <= mid) {
                    if (++streak == k) { bouquets++; streak = 0; }
                } else streak = 0;
            }
            if (bouquets >= m) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    public static void main(String[] args) {
        LC1482_MinDaysMakeMBouquets sol = new LC1482_MinDaysMakeMBouquets();
        System.out.println(sol.minDays(new int[]{1,10,3,10,2}, 3, 1)); // 3
    }
}
