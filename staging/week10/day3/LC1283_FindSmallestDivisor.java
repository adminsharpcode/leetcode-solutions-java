/**
 * Problem: 1283. Find the Smallest Divisor Given a Threshold
 * Difficulty: Medium
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Binary search smallest integer divisor d in [1, max] where sum(ceil(nums[i] / d)) <= threshold.
 *
 * Time Complexity: O(N log M)
 * Space Complexity: O(1)
 */
public class LC1283_FindSmallestDivisor {
    public int smallestDivisor(int[] nums, int threshold) {
        int lo = 1, hi = 0;
        for (int n : nums) hi = Math.max(hi, n);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int sum = 0;
            for (int n : nums) sum += (n + mid - 1) / mid;
            if (sum <= threshold) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    public static void main(String[] args) {
        LC1283_FindSmallestDivisor sol = new LC1283_FindSmallestDivisor();
        System.out.println(sol.smallestDivisor(new int[]{1,2,5,9}, 6)); // 5
    }
}
