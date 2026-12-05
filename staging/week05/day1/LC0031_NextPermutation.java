import java.util.*;

/**
 * Problem: 31. Next Permutation
 * Difficulty: Medium
 * Category: Array, Two Pointers
 *
 * Algorithm:
 * Scan right-to-left to locate the first decreasing pivot nums[i] < nums[i+1].
 * Swap with the smallest larger suffix element, then reverse the suffix.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0031_NextPermutation {
    public void nextPermutation(int[] nums) {
        int i = nums.length - 2;
        while (i >= 0 && nums[i] >= nums[i + 1]) i--;
        if (i >= 0) {
            int j = nums.length - 1;
            while (nums[j] <= nums[i]) j--;
            swap(nums, i, j);
        }
        reverse(nums, i + 1, nums.length - 1);
    }

    private void swap(int[] a, int i, int j) {
        int t = a[i]; a[i] = a[j]; a[j] = t;
    }

    private void reverse(int[] a, int l, int r) {
        while (l < r) swap(a, l++, r--);
    }

    public static void main(String[] args) {
        LC0031_NextPermutation sol = new LC0031_NextPermutation();
        int[] a = {1, 2, 3};
        sol.nextPermutation(a);
        System.out.println(Arrays.toString(a));
    }
}
