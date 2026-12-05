/**
 * Problem: 647. Palindromic Substrings
 * Difficulty: Medium
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Expand around all 2N - 1 odd and even centers counting matching palindromic substrings.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(1)
 */
public class LC0647_PalindromicSubstrings {
    public int countSubstrings(String s) {
        int total = 0;
        for (int i = 0; i < s.length(); i++) {
            total += expand(s, i, i) + expand(s, i, i + 1);
        }
        return total;
    }

    private int expand(String s, int l, int r) {
        int cnt = 0;
        while (l >= 0 && r < s.length() && s.charAt(l--) == s.charAt(r++)) cnt++;
        return cnt;
    }

    public static void main(String[] args) {
        LC0647_PalindromicSubstrings sol = new LC0647_PalindromicSubstrings();
        System.out.println(sol.countSubstrings("aaa")); // 6
    }
}
