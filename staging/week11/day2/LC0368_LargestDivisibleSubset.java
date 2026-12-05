import java.util.*;

/**
 * Problem: 368. Largest Divisible Subset
 * Difficulty: Medium
 * Category: Array, Math, Dynamic Programming, Sorting
 *
 * Algorithm:
 * Sort array; LIS-style DP linking divisibility chains nums[i] % nums[j] == 0 and backtracking max end.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC0368_LargestDivisibleSubset {
    public List<Integer> largestDivisibleSubset(int[] nums) {
        Arrays.sort(nums);
        int n = nums.length, maxIdx = 0;
        int[] dp = new int[n], prev = new int[n];
        Arrays.fill(dp, 1); Arrays.fill(prev, -1);
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                if (nums[i] % nums[j] == 0 && dp[j] + 1 > dp[i]) {
                    dp[i] = dp[j] + 1; prev[i] = j;
                }
            }
            if (dp[i] > dp[maxIdx]) maxIdx = i;
        }
        LinkedList<Integer> res = new LinkedList<>();
        for (int k = maxIdx; k != -1; k = prev[k]) res.addFirst(nums[k]);
        return res;
    }

    public static void main(String[] args) {
        LC0368_LargestDivisibleSubset sol = new LC0368_LargestDivisibleSubset();
        System.out.println(sol.largestDivisibleSubset(new int[]{1, 2, 4, 8}));
    }
}
