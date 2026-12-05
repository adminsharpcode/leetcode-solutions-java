/**
 * Problem: 9. Palindrome Number
 * Difficulty: Easy
 * Category: Math
 *
 * Algorithm:
 * Reverse only the second half of digits and compare with the remaining first half without extra string allocation.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0009_PalindromeNumber {

    public boolean isPalindrome(int x) {
        if (x < 0 || (x % 10 == 0 && x != 0)) return false;
        int half = 0;
        while (x > half) {
            half = half * 10 + x % 10;
            x /= 10;
        }
        return x == half || x == half / 10;
    }

    public static void main(String[] args) {
        LC0009_PalindromeNumber sol = new LC0009_PalindromeNumber();
        System.out.println(sol.isPalindrome(121));  // true
        System.out.println(sol.isPalindrome(-121)); // false
    }
}
