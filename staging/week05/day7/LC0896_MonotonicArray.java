/**
 * Problem: 896. Monotonic Array
 * Difficulty: Easy
 * Category: Array
 *
 * Algorithm:
 * Single pass tracking two flags inc and dec across adjacent pairs.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0896_MonotonicArray {
    public boolean isMonotonic(int[] nums) {
        boolean inc = true, dec = true;
        for (int i = 1; i < nums.length; i++) {
            if (nums[i] > nums[i - 1]) dec = false;
            if (nums[i] < nums[i - 1]) inc = false;
        }
        return inc || dec;
    }

    public static void main(String[] args) {
        LC0896_MonotonicArray sol = new LC0896_MonotonicArray();
        System.out.println(sol.isMonotonic(new int[]{1, 2, 2, 3})); // true
    }
}
