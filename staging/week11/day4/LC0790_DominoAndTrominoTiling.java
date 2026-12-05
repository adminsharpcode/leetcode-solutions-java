/**
 * Problem: 790. Domino and Tromino Tiling
 * Difficulty: Medium
 * Category: Dynamic Programming
 *
 * Algorithm:
 * Closed-form linear DP recurrence dp[i] = (2 * dp[i - 1] + dp[i - 3]) % MOD.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0790_DominoAndTrominoTiling {
    public int numTilings(int n) {
        if (n <= 2) return n;
        long mod = 1_000_000_007L;
        long[] dp = new long[n + 1];
        dp[0] = 1; dp[1] = 1; dp[2] = 2;
        for (int i = 3; i <= n; i++) dp[i] = (2 * dp[i - 1] + dp[i - 3]) % mod;
        return (int) dp[n];
    }

    public static void main(String[] args) {
        LC0790_DominoAndTrominoTiling sol = new LC0790_DominoAndTrominoTiling();
        System.out.println(sol.numTilings(3)); // 5
    }
}
