import java.util.*;

/**
 * Problem: 905. Sort Array By Parity
 * Difficulty: Easy
 * Category: Array, Two Pointers, Sorting
 *
 * Algorithm:
 * In-place two-pointer partition pushing even integers left and odd integers right.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0905_SortArrayByParity {
    public int[] sortArrayByParity(int[] nums) {
        int l = 0, r = nums.length - 1;
        while (l < r) {
            if ((nums[l] & 1) == 1 && (nums[r] & 1) == 0) {
                int tmp = nums[l]; nums[l] = nums[r]; nums[r] = tmp;
            }
            if ((nums[l] & 1) == 0) l++;
            if ((nums[r] & 1) == 1) r--;
        }
        return nums;
    }

    public static void main(String[] args) {
        LC0905_SortArrayByParity sol = new LC0905_SortArrayByParity();
        System.out.println(Arrays.toString(sol.sortArrayByParity(new int[]{3, 1, 2, 4})));
    }
}
