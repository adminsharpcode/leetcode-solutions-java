/**
 * Problem: 7. Reverse Integer
 * Difficulty: Medium
 * Category: Math
 *
 * Algorithm:
 * Pop digits via modulo 10 and push onto reversed accumulator while checking 32-bit signed overflow bounds before multiplication.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0007_ReverseInteger {

    public int reverse(int x) {
        int rev = 0;
        while (x != 0) {
            int digit = x % 10;
            x /= 10;
            if (rev > Integer.MAX_VALUE / 10 || (rev == Integer.MAX_VALUE / 10 && digit > 7)) return 0;
            if (rev < Integer.MIN_VALUE / 10 || (rev == Integer.MIN_VALUE / 10 && digit < -8)) return 0;
            rev = rev * 10 + digit;
        }
        return rev;
    }

    public static void main(String[] args) {
        LC0007_ReverseInteger sol = new LC0007_ReverseInteger();
        System.out.println(sol.reverse(123));   // 321
        System.out.println(sol.reverse(-123));  // -321
    }
}
