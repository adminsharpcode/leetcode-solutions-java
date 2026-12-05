import java.util.*;

/**
 * Problem: 907. Sum of Subarray Minimums
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Stack, Monotonic Stack
 *
 * Algorithm:
 * Monotonic increasing index stack calculates left and right span boundaries per element avoiding duplicate ties.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0907_SumOfSubarrayMinimums {
    public int sumSubarrayMins(int[] arr) {
        long mod = 1_000_000_007L, sum = 0;
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i <= arr.length; i++) {
            int cur = (i == arr.length) ? 0 : arr[i];
            while (!st.isEmpty() && arr[st.peek()] >= cur) {
                int mid = st.pop();
                int left = st.isEmpty() ? -1 : st.peek();
                sum = (sum + (long) arr[mid] * (mid - left) * (i - mid)) % mod;
            }
            st.push(i);
        }
        return (int) sum;
    }

    public static void main(String[] args) {
        LC0907_SumOfSubarrayMinimums sol = new LC0907_SumOfSubarrayMinimums();
        System.out.println(sol.sumSubarrayMins(new int[]{3, 1, 2, 4})); // 17
    }
}
