import java.util.*;

/**
 * Problem: 313. Super Ugly Number
 * Difficulty: Medium
 * Category: Array, Math, Dynamic Programming
 *
 * Algorithm:
 * Maintain k prime pointer indices over DP sequence advancing all pointers matching step minimum.
 *
 * Time Complexity: O(N * K)
 * Space Complexity: O(N + K)
 */
public class LC0313_SuperUglyNumber {
    public int nthSuperUglyNumber(int n, int[] primes) {
        long[] dp = new long[n];
        dp[0] = 1;
        int k = primes.length;
        int[] ptr = new int[k];
        for (int i = 1; i < n; i++) {
            long min = Long.MAX_VALUE;
            for (int j = 0; j < k; j++) min = Math.min(min, dp[ptr[j]] * primes[j]);
            dp[i] = min;
            for (int j = 0; j < k; j++) if (dp[ptr[j]] * primes[j] == min) ptr[j]++;
        }
        return (int) dp[n - 1];
    }

    public static void main(String[] args) {
        LC0313_SuperUglyNumber sol = new LC0313_SuperUglyNumber();
        System.out.println(sol.nthSuperUglyNumber(12, new int[]{2, 7, 13, 19})); // 32
    }
}
