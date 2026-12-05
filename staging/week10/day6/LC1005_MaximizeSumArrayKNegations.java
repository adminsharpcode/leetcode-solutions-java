import java.util.*;

/**
 * Problem: 1005. Maximize Sum Of Array After K Negations
 * Difficulty: Easy
 * Category: Array, Greedy, Sorting
 *
 * Algorithm:
 * Sort array flipping negative values first; if odd flips remain, negate the smallest absolute element.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC1005_MaximizeSumArrayKNegations {
    public int largestSumAfterKNegations(int[] nums, int k) {
        Arrays.sort(nums);
        for (int i = 0; i < nums.length && k > 0 && nums[i] < 0; i++) {
            nums[i] = -nums[i];
            k--;
        }
        int sum = 0, min = Integer.MAX_VALUE;
        for (int n : nums) { sum += n; min = Math.min(min, n); }
        return sum - (k % 2) * 2 * min;
    }

    public static void main(String[] args) {
        LC1005_MaximizeSumArrayKNegations sol = new LC1005_MaximizeSumArrayKNegations();
        System.out.println(sol.largestSumAfterKNegations(new int[]{4,2,3}, 1)); // 5
    }
}
