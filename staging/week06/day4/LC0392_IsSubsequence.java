/**
 * Problem: 392. Is Subsequence
 * Difficulty: Easy
 * Category: Two Pointers, String, Dynamic Programming
 *
 * Algorithm:
 * Two pointers advancing through s whenever characters match across t.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0392_IsSubsequence {
    public boolean isSubsequence(String s, String t) {
        int i = 0;
        for (int j = 0; j < t.length() && i < s.length(); j++) {
            if (s.charAt(i) == t.charAt(j)) i++;
        }
        return i == s.length();
    }

    public static void main(String[] args) {
        LC0392_IsSubsequence sol = new LC0392_IsSubsequence();
        System.out.println(sol.isSubsequence("abc", "ahbgdc")); // true
    }
}
