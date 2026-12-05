import java.util.*;

/**
 * Problem: 922. Sort Array By Parity II
 * Difficulty: Easy
 * Category: Array, Two Pointers, Sorting
 *
 * Algorithm:
 * Dual pointers on even and odd indices swapping whenever nums[even] is odd and nums[odd] is even.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0922_SortArrayByParityII {
    public int[] sortArrayByParityII(int[] nums) {
        int oddIdx = 1;
        for (int evenIdx = 0; evenIdx < nums.length; evenIdx += 2) {
            if ((nums[evenIdx] & 1) == 1) {
                while ((nums[oddIdx] & 1) == 1) oddIdx += 2;
                int tmp = nums[evenIdx]; nums[evenIdx] = nums[oddIdx]; nums[oddIdx] = tmp;
            }
        }
        return nums;
    }

    public static void main(String[] args) {
        LC0922_SortArrayByParityII sol = new LC0922_SortArrayByParityII();
        System.out.println(Arrays.toString(sol.sortArrayByParityII(new int[]{4, 2, 5, 7})));
    }
}
