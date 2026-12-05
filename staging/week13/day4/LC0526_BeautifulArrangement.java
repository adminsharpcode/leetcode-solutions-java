/**
 * Problem: 526. Beautiful Arrangement
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Backtracking, Bit Manipulation, Bitmask
 *
 * Algorithm:
 * Bitmask DP over assigned positions counting permutations where val % pos == 0 or pos % val == 0.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(2^N)
 */
public class LC0526_BeautifulArrangement {
    public int countArrangement(int n) {
        int[] dp = new int[1 << n];
        dp[0] = 1;
        for (int mask = 0; mask < (1 << n); mask++) {
            int pos = Integer.bitCount(mask) + 1;
            for (int v = 1; v <= n; v++) {
                int bit = 1 << (v - 1);
                if ((mask & bit) == 0 && (v % pos == 0 || pos % v == 0)) {
                    dp[mask | bit] += dp[mask];
                }
            }
        }
        return dp[(1 << n) - 1];
    }

    public static void main(String[] args) {
        LC0526_BeautifulArrangement sol = new LC0526_BeautifulArrangement();
        System.out.println(sol.countArrangement(2)); // 2
    }
}
