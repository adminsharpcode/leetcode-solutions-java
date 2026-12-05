import java.util.*;

/**
 * Problem: 935. Knight Dialer
 * Difficulty: Medium
 * Category: Dynamic Programming
 *
 * Algorithm:
 * Sparse transition DP across keypad digits 0..9 iterated n - 1 hops modulo 10^9 + 7.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0935_KnightDialer {
    public int knightDialer(int n) {
        long mod = 1_000_000_007L;
        int[][] moves = {{4,6},{6,8},{7,9},{4,8},{0,3,9},{},{0,1,7},{2,6},{1,3},{2,4}};
        long[] dp = new long[10];
        Arrays.fill(dp, 1);
        for (int hop = 1; hop < n; hop++) {
            long[] next = new long[10];
            for (int d = 0; d < 10; d++) {
                for (int nb : moves[d]) next[nb] = (next[nb] + dp[d]) % mod;
            }
            dp = next;
        }
        long sum = 0;
        for (long v : dp) sum = (sum + v) % mod;
        return (int) sum;
    }

    public static void main(String[] args) {
        LC0935_KnightDialer sol = new LC0935_KnightDialer();
        System.out.println(sol.knightDialer(2)); // 20
    }
}
