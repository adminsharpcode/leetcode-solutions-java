/**
 * Problem: 920. Number of Music Playlists
 * Difficulty: Hard
 * Category: Math, Dynamic Programming, Combinatorics
 *
 * Algorithm:
 * 2D DP dp[i][j] = playlists of length i using j unique songs introducing a new song or replaying after k gap.
 *
 * Time Complexity: O(G * N)
 * Space Complexity: O(G * N)
 */
public class LC0920_NumberOfMusicPlaylists {
    public int numMusicPlaylists(int n, int goal, int k) {
        long mod = 1_000_000_007L;
        long[][] dp = new long[goal + 1][n + 1];
        dp[0][0] = 1;
        for (int i = 1; i <= goal; i++) {
            for (int j = 1; j <= n; j++) {
                dp[i][j] = (dp[i - 1][j - 1] * (n - j + 1)) % mod;
                if (j > k) dp[i][j] = (dp[i][j] + dp[i - 1][j] * (j - k)) % mod;
            }
        }
        return (int) dp[goal][n];
    }

    public static void main(String[] args) {
        LC0920_NumberOfMusicPlaylists sol = new LC0920_NumberOfMusicPlaylists();
        System.out.println(sol.numMusicPlaylists(3, 3, 1)); // 6
    }
}
