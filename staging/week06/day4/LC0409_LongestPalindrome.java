/**
 * Problem: 409. Longest Palindrome
 * Difficulty: Easy
 * Category: Hash Table, String, Greedy
 *
 * Algorithm:
 * Count ASCII frequencies; pair every even part and include at most one odd center character.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0409_LongestPalindrome {
    public int longestPalindrome(String s) {
        int[] freq = new int[128];
        for (char c : s.toCharArray()) freq[c]++;
        int len = 0;
        for (int f : freq) {
            len += (f / 2) * 2;
            if (len % 2 == 0 && f % 2 == 1) len++;
        }
        return len;
    }

    public static void main(String[] args) {
        LC0409_LongestPalindrome sol = new LC0409_LongestPalindrome();
        System.out.println(sol.longestPalindrome("abccccdd")); // 7
    }
}
