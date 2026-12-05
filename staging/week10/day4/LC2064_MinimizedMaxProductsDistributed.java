/**
 * Problem: 2064. Minimized Maximum of Products Distributed to Any Store
 * Difficulty: Medium
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Binary search upper bound x per store checking sum(ceil(q / x)) <= n stores.
 *
 * Time Complexity: O(M log Q)
 * Space Complexity: O(1)
 */
public class LC2064_MinimizedMaxProductsDistributed {
    public int minimizedMaximum(int n, int[] quantities) {
        int lo = 1, hi = 0;
        for (int q : quantities) hi = Math.max(hi, q);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int stores = 0;
            for (int q : quantities) stores += (q + mid - 1) / mid;
            if (stores <= n) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    public static void main(String[] args) {
        LC2064_MinimizedMaxProductsDistributed sol = new LC2064_MinimizedMaxProductsDistributed();
        System.out.println(sol.minimizedMaximum(6, new int[]{11, 6})); // 3
    }
}
