/**
 * Problem: 214. Shortest Palindrome
 * Difficulty: Hard
 * Category: String, Rolling Hash, KMP
 *
 * Algorithm:
 * KMP failure table on s + "#" + reverse(s) yields the longest palindromic prefix length directly.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0214_ShortestPalindrome {
    public String shortestPalindrome(String s) {
        String rev = new StringBuilder(s).reverse().toString();
        String combined = s + "#" + rev;
        int[] lps = new int[combined.length()];
        for (int i = 1; i < combined.length(); i++) {
            int j = lps[i - 1];
            while (j > 0 && combined.charAt(i) != combined.charAt(j)) j = lps[j - 1];
            if (combined.charAt(i) == combined.charAt(j)) j++;
            lps[i] = j;
        }
        return rev.substring(0, s.length() - lps[combined.length() - 1]) + s;
    }

    public static void main(String[] args) {
        LC0214_ShortestPalindrome sol = new LC0214_ShortestPalindrome();
        System.out.println(sol.shortestPalindrome("aacecaaa")); // aaacecaaa
    }
}
