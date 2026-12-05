/**
 * Problem: 344. Reverse String
 * Difficulty: Easy
 * Category: Two Pointers, String
 *
 * Algorithm:
 * In-place inward two-pointer character swap.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0344_ReverseString {
    public void reverseString(char[] s) {
        int l = 0, r = s.length - 1;
        while (l < r) {
            char tmp = s[l]; s[l++] = s[r]; s[r--] = tmp;
        }
    }

    public static void main(String[] args) {
        LC0344_ReverseString sol = new LC0344_ReverseString();
        char[] c = "hello".toCharArray();
        sol.reverseString(c);
        System.out.println(new String(c)); // olleh
    }
}
