import java.util.*;

/**
 * Problem: 2104. Sum of Subarray Ranges
 * Difficulty: Medium
 * Category: Array, Stack, Monotonic Stack
 *
 * Algorithm:
 * Sum of (max - min) across all subarrays equals sum(subarray maxes) - sum(subarray mins) via monotonic stacks.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC2104_SumOfSubarrayRanges {
    public long subArrayRanges(int[] nums) {
        return sumContrib(nums, true) - sumContrib(nums, false);
    }

    private long sumContrib(int[] nums, boolean findMax) {
        long res = 0;
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i <= nums.length; i++) {
            while (!st.isEmpty() && (i == nums.length || (findMax ? nums[st.peek()] <= nums[i] : nums[st.peek()] >= nums[i]))) {
                int mid = st.pop(), left = st.isEmpty() ? -1 : st.peek();
                res += (long) nums[mid] * (mid - left) * (i - mid);
            }
            st.push(i);
        }
        return res;
    }

    public static void main(String[] args) {
        LC2104_SumOfSubarrayRanges sol = new LC2104_SumOfSubarrayRanges();
        System.out.println(sol.subArrayRanges(new int[]{1, 2, 3})); // 4
    }
}
