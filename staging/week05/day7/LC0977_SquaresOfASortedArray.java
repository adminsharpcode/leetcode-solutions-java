import java.util.*;

/**
 * Problem: 977. Squares of a Sorted Array
 * Difficulty: Easy
 * Category: Array, Two Pointers, Sorting
 *
 * Algorithm:
 * Two pointers at extremes compare absolute values and fill result backward from largest square.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0977_SquaresOfASortedArray {
    public int[] sortedSquares(int[] nums) {
        int n = nums.length, l = 0, r = n - 1, pos = n - 1;
        int[] out = new int[n];
        while (l <= r) {
            if (Math.abs(nums[l]) > Math.abs(nums[r])) {
                out[pos--] = nums[l] * nums[l];
                l++;
            } else {
                out[pos--] = nums[r] * nums[r];
                r--;
            }
        }
        return out;
    }

    public static void main(String[] args) {
        LC0977_SquaresOfASortedArray sol = new LC0977_SquaresOfASortedArray();
        System.out.println(Arrays.toString(sol.sortedSquares(new int[]{-4, -1, 0, 3, 10})));
    }
}
