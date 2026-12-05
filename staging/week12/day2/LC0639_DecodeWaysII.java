/**
 * Problem: 639. Decode Ways II
 * Difficulty: Hard
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Constant-space 1D DP handling single-digit and two-digit '*' wildcard multiplicities modulo 10^9 + 7.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0639_DecodeWaysII {
    public int numDecodings(String s) {
        long mod = 1_000_000_007L;
        long prev2 = 1, prev1 = s.charAt(0) == '*' ? 9 : (s.charAt(0) == '0' ? 0 : 1);
        for (int i = 1; i < s.length(); i++) {
            char c = s.charAt(i), p = s.charAt(i - 1);
            long single = c == '*' ? 9 : (c == '0' ? 0 : 1);
            long pair = 0;
            if (p == '*' && c == '*') pair = 15;
            else if (p == '*') pair = (c <= '6') ? 2 : 1;
            else if (c == '*') pair = (p == '1') ? 9 : (p == '2' ? 6 : 0);
            else {
                int val = (p - '0') * 10 + (c - '0');
                if (val >= 10 && val <= 26) pair = 1;
            }
            long cur = (single * prev1 + pair * prev2) % mod;
            prev2 = prev1; prev1 = cur;
        }
        return (int) prev1;
    }

    public static void main(String[] args) {
        LC0639_DecodeWaysII sol = new LC0639_DecodeWaysII();
        System.out.println(sol.numDecodings("1*")); // 18
    }
}
