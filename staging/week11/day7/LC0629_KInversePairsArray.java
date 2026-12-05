/**
 * Problem: 629. K Inverse Pairs Array
 * Difficulty: Hard
 * Category: Dynamic Programming
 *
 * Algorithm:
 * Sliding-window prefix optimization over dp[i][j] = sum_{t=0..min(j, i-1)} dp[i-1][j-t].
 *
 * Time Complexity: O(N * K)
 * Space Complexity: O(K)
 */
public class LC0629_KInversePairsArray {
    public int kInversePairs(int n, int k) {
        long mod = 1_000_000_007L;
        long[] dp = new long[k + 1];
        dp[0] = 1;
        for (int i = 1; i <= n; i++) {
            long[] next = new long[k + 1];
            long win = 0;
            for (int j = 0; j <= k; j++) {
                win = (win + dp[j]) % mod;
                if (j >= i) win = (win - dp[j - i] + mod) % mod;
                next[j] = win;
            }
            dp = next;
        }
        return (int) dp[k];
    }

    public static void main(String[] args) {
        LC0629_KInversePairsArray sol = new LC0629_KInversePairsArray();
        System.out.println(sol.kInversePairs(3, 1)); // 2
    }
}
