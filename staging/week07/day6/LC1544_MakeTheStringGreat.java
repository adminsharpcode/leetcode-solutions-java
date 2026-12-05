/**
 * Problem: 1544. Make The String Great
 * Difficulty: Easy
 * Category: String, Stack
 *
 * Algorithm:
 * Cancel adjacent characters differing by ASCII case offset 32 using a StringBuilder stack.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1544_MakeTheStringGreat {
    public String makeGood(String s) {
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            int len = sb.length();
            if (len > 0 && Math.abs(sb.charAt(len - 1) - c) == 32) sb.deleteCharAt(len - 1);
            else sb.append(c);
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC1544_MakeTheStringGreat sol = new LC1544_MakeTheStringGreat();
        System.out.println(sol.makeGood("leEeetcode")); // leetcode
    }
}
