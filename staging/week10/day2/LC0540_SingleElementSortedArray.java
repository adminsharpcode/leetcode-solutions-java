/**
 * Problem: 540. Single Element in a Sorted Array
 * Difficulty: Medium
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Force mid even; intact pairs satisfy nums[mid] == nums[mid + 1], narrowing search strictly past pair.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0540_SingleElementSortedArray {
    public int singleNonDuplicate(int[] nums) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if ((mid & 1) == 1) mid--;
            if (nums[mid] == nums[mid + 1]) lo = mid + 2;
            else hi = mid;
        }
        return nums[lo];
    }

    public static void main(String[] args) {
        LC0540_SingleElementSortedArray sol = new LC0540_SingleElementSortedArray();
        System.out.println(sol.singleNonDuplicate(new int[]{1,1,2,3,3,4,4,8,8})); // 2
    }
}
