import java.util.*;

/**
 * Problem: 1262. Greatest Sum Divisible by Three
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Greedy, Sorting
 *
 * Algorithm:
 * 3-remainder DP tracking max achievable sum for modulo 0, 1, and 2 buckets.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1262_GreatestSumDivisibleByThree {
    public int maxSumDivThree(int[] nums) {
        int[] dp = {0, Integer.MIN_VALUE, Integer.MIN_VALUE};
        for (int n : nums) {
            int[] next = dp.clone();
            for (int r = 0; r < 3; r++) {
                if (dp[r] != Integer.MIN_VALUE) {
                    int nr = (r + n) % 3;
                    next[nr] = Math.max(next[nr], dp[r] + n);
                }
            }
            dp = next;
        }
        return dp[0];
    }

    public static void main(String[] args) {
        LC1262_GreatestSumDivisibleByThree sol = new LC1262_GreatestSumDivisibleByThree();
        System.out.println(sol.maxSumDivThree(new int[]{3,6,5,1,8})); // 18
    }
}
