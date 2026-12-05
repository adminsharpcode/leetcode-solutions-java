import java.util.*;

/**
 * Problem: 628. Maximum Product of Three Numbers
 * Difficulty: Easy
 * Category: Array, Math, Sorting
 *
 * Algorithm:
 * Answer is max of (largest 3 elements) or (smallest 2 negatives * largest positive).
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0628_MaxProductOfThreeNumbers {
    public int maximumProduct(int[] nums) {
        Arrays.sort(nums);
        int n = nums.length;
        return Math.max(nums[n - 1] * nums[n - 2] * nums[n - 3], nums[0] * nums[1] * nums[n - 1]);
    }

    public static void main(String[] args) {
        LC0628_MaxProductOfThreeNumbers sol = new LC0628_MaxProductOfThreeNumbers();
        System.out.println(sol.maximumProduct(new int[]{-100, -98, -1, 2, 3, 4})); // 39200
    }
}
