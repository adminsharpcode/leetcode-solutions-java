/**
 * Problem: 724. Find Pivot Index
 * Difficulty: Easy
 * Category: Array, Prefix Sum
 *
 * Algorithm:
 * Compute total sum, then scan maintaining left sum; pivot exists where left == total - left - nums[i].
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0724_FindPivotIndex {
    public int pivotIndex(int[] nums) {
        int total = 0;
        for (int n : nums) total += n;
        int left = 0;
        for (int i = 0; i < nums.length; i++) {
            if (left == total - left - nums[i]) return i;
            left += nums[i];
        }
        return -1;
    }

    public static void main(String[] args) {
        LC0724_FindPivotIndex sol = new LC0724_FindPivotIndex();
        System.out.println(sol.pivotIndex(new int[]{1, 7, 3, 6, 5, 6})); // 3
    }
}
