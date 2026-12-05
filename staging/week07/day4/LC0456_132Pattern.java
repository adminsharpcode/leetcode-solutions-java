import java.util.*;

/**
 * Problem: 456. 132 Pattern
 * Difficulty: Medium
 * Category: Array, Binary Search, Stack, Monotonic Stack
 *
 * Algorithm:
 * Scan right-to-left maintaining monotonic decreasing stack for nums[j] and maximizing popped second element nums[k].
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0456_132Pattern {
    public boolean find132pattern(int[] nums) {
        Deque<Integer> st = new ArrayDeque<>();
        int third = Integer.MIN_VALUE;
        for (int i = nums.length - 1; i >= 0; i--) {
            if (nums[i] < third) return true;
            while (!st.isEmpty() && nums[i] > st.peek()) third = st.pop();
            st.push(nums[i]);
        }
        return false;
    }

    public static void main(String[] args) {
        LC0456_132Pattern sol = new LC0456_132Pattern();
        System.out.println(sol.find132pattern(new int[]{3, 1, 4, 2})); // true
    }
}
