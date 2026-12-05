/**
 * Problem: 2466. Count Ways To Build Good Strings
 * Difficulty: Medium
 * Category: Dynamic Programming
 *
 * Algorithm:
 * Count valid lengths i up to high via transitions from i - zero and i - one modulo 10^9 + 7.
 *
 * Time Complexity: O(H)
 * Space Complexity: O(H)
 */
public class LC2466_CountWaysBuildGoodStrings {
    public int countGoodStrings(int low, int high, int zero, int one) {
        long mod = 1_000_000_007L;
        long[] dp = new long[high + 1];
        dp[0] = 1;
        long total = 0;
        for (int i = 1; i <= high; i++) {
            if (i >= zero) dp[i] = (dp[i] + dp[i - zero]) % mod;
            if (i >= one) dp[i] = (dp[i] + dp[i - one]) % mod;
            if (i >= low) total = (total + dp[i]) % mod;
        }
        return (int) total;
    }

    public static void main(String[] args) {
        LC2466_CountWaysBuildGoodStrings sol = new LC2466_CountWaysBuildGoodStrings();
        System.out.println(sol.countGoodStrings(3, 3, 1, 1)); // 8
    }
}
