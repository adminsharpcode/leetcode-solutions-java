import java.util.*;

/**
 * Problem: 1480. Running Sum of 1d Array
 * Difficulty: Easy
 * Category: Array, Prefix Sum
 *
 * Algorithm:
 * Accumulate prefix totals sequentially in-place across indices 1..n-1.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1480_RunningSumOf1dArray {
    public int[] runningSum(int[] nums) {
        for (int i = 1; i < nums.length; i++) nums[i] += nums[i - 1];
        return nums;
    }

    public static void main(String[] args) {
        LC1480_RunningSumOf1dArray sol = new LC1480_RunningSumOf1dArray();
        System.out.println(Arrays.toString(sol.runningSum(new int[]{1, 2, 3, 4})));
    }
}
