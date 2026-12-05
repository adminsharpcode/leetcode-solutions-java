/**
 * Problem: 410. Split Array Largest Sum
 * Difficulty: Hard
 * Category: Array, Binary Search, Dynamic Programming, Greedy
 *
 * Algorithm:
 * Binary search feasible maximum subarray sum threshold in [maxElem, totalSum] checked greedily in O(N).
 *
 * Time Complexity: O(N log S)
 * Space Complexity: O(1)
 */
public class LC0410_SplitArrayLargestSum {
    public int splitArray(int[] nums, int k) {
        int lo = 0, hi = 0;
        for (int n : nums) { lo = Math.max(lo, n); hi += n; }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (canSplit(nums, k, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean canSplit(int[] nums, int k, int cap) {
        int parts = 1, sum = 0;
        for (int n : nums) {
            if (sum + n > cap) { parts++; sum = n; }
            else sum += n;
        }
        return parts <= k;
    }

    public static void main(String[] args) {
        LC0410_SplitArrayLargestSum sol = new LC0410_SplitArrayLargestSum();
        System.out.println(sol.splitArray(new int[]{7,2,5,10,8}, 2)); // 18
    }
}
