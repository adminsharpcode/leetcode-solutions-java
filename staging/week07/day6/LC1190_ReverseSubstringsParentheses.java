import java.util.*;

/**
 * Problem: 1190. Reverse Substrings Between Each Pair of Parentheses
 * Difficulty: Medium
 * Category: String, Stack
 *
 * Algorithm:
 * Stack stores outer StringBuilders; on ')', reverse current buffer and append onto outer buffer.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC1190_ReverseSubstringsParentheses {
    public String reverseParentheses(String s) {
        Deque<StringBuilder> st = new ArrayDeque<>();
        StringBuilder cur = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (c == '(') { st.push(cur); cur = new StringBuilder(); }
            else if (c == ')') { cur = st.pop().append(cur.reverse()); }
            else cur.append(c);
        }
        return cur.toString();
    }

    public static void main(String[] args) {
        LC1190_ReverseSubstringsParentheses sol = new LC1190_ReverseSubstringsParentheses();
        System.out.println(sol.reverseParentheses("(u(love)i)")); // iloveu
    }
}
