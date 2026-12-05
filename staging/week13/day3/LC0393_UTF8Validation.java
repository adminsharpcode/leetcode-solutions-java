/**
 * Problem: 393. UTF-8 Validation
 * Difficulty: Medium
 * Category: Array, Bit Manipulation
 *
 * Algorithm:
 * Track expected continuation byte count from leading byte bit prefixes validating 10xxxxxx tails.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0393_UTF8Validation {
    public boolean validUtf8(int[] data) {
        int rem = 0;
        for (int b : data) {
            if (rem == 0) {
                if ((b >> 5) == 0b110) rem = 1;
                else if ((b >> 4) == 0b1110) rem = 2;
                else if ((b >> 3) == 0b11110) rem = 3;
                else if ((b >> 7) != 0) return false;
            } else {
                if ((b >> 6) != 0b10) return false;
                rem--;
            }
        }
        return rem == 0;
    }

    public static void main(String[] args) {
        LC0393_UTF8Validation sol = new LC0393_UTF8Validation();
        System.out.println(sol.validUtf8(new int[]{197, 130, 1})); // true
    }
}
