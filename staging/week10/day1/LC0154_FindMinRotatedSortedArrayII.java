/**
 * Problem: 154. Find Minimum in Rotated Sorted Array II
 * Difficulty: Hard
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Modified binary search comparing mid against right; shrink right by 1 when nums[mid] == nums[right].
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0154_FindMinRotatedSortedArrayII {
    public int findMin(int[] nums) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] < nums[hi]) hi = mid;
            else if (nums[mid] > nums[hi]) lo = mid + 1;
            else hi--;
        }
        return nums[lo];
    }

    public static void main(String[] args) {
        LC0154_FindMinRotatedSortedArrayII sol = new LC0154_FindMinRotatedSortedArrayII();
        System.out.println(sol.findMin(new int[]{2, 2, 2, 0, 1})); // 0
    }
}
