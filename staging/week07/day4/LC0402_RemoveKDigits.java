import java.util.*;

/**
 * Problem: 402. Remove K Digits
 * Difficulty: Medium
 * Category: String, Stack, Greedy, Monotonic Stack
 *
 * Algorithm:
 * Monotonic increasing digit stack dropping larger preceding digits up to k times, then strip leading zeros.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0402_RemoveKDigits {
    public String removeKdigits(String num, int k) {
        StringBuilder st = new StringBuilder();
        for (char d : num.toCharArray()) {
            while (k > 0 && st.length() > 0 && st.charAt(st.length() - 1) > d) {
                st.deleteCharAt(st.length() - 1);
                k--;
            }
            if (st.length() > 0 || d != '0') st.append(d);
        }
        while (k > 0 && st.length() > 0) { st.deleteCharAt(st.length() - 1); k--; }
        return st.length() == 0 ? "0" : st.toString();
    }

    public static void main(String[] args) {
        LC0402_RemoveKDigits sol = new LC0402_RemoveKDigits();
        System.out.println(sol.removeKdigits("1432219", 3)); // 1219
    }
}
