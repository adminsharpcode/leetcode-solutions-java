/**
 * Problem: 940. Distinct Subsequences II
 * Difficulty: Hard
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Track subsequence counts ending in each character 'a'..'z'; appending c sets ends[c] = (total + 1) % MOD.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0940_DistinctSubsequencesII {
    public int distinctSubseqII(String s) {
        long mod = 1_000_000_007L, total = 0;
        long[] ends = new long[26];
        for (char c : s.toCharArray()) {
            long prev = ends[c - 'a'];
            ends[c - 'a'] = (total + 1) % mod;
            total = (total + ends[c - 'a'] - prev + mod) % mod;
        }
        return (int) total;
    }

    public static void main(String[] args) {
        LC0940_DistinctSubsequencesII sol = new LC0940_DistinctSubsequencesII();
        System.out.println(sol.distinctSubseqII("abc")); // 7
    }
}
