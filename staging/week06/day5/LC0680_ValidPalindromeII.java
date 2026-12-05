/**
 * Problem: 680. Valid Palindrome II
 * Difficulty: Easy
 * Category: Two Pointers, String, Greedy
 *
 * Algorithm:
 * Two pointers inward; at first mismatch verify whether skipping left or skipping right yields a palindrome.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0680_ValidPalindromeII {
    public boolean validPalindrome(String s) {
        int l = 0, r = s.length() - 1;
        while (l < r) {
            if (s.charAt(l) != s.charAt(r)) {
                return isPal(s, l + 1, r) || isPal(s, l, r - 1);
            }
            l++; r--;
        }
        return true;
    }

    private boolean isPal(String s, int l, int r) {
        while (l < r) if (s.charAt(l++) != s.charAt(r--)) return false;
        return true;
    }

    public static void main(String[] args) {
        LC0680_ValidPalindromeII sol = new LC0680_ValidPalindromeII();
        System.out.println(sol.validPalindrome("abca")); // true
    }
}
