import java.util.*;

/**
 * Problem: 1249. Minimum Remove to Make Valid Parentheses
 * Difficulty: Medium
 * Category: String, Stack
 *
 * Algorithm:
 * Stack records unmatched '(' indices; mark unmatched ')' and leftover '(' with placeholder '*' before compacting.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1249_MinRemoveValidParentheses {
    public String minRemoveToMakeValid(String s) {
        char[] arr = s.toCharArray();
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] == '(') st.push(i);
            else if (arr[i] == ')') {
                if (!st.isEmpty()) st.pop();
                else arr[i] = '*';
            }
        }
        while (!st.isEmpty()) arr[st.pop()] = '*';
        StringBuilder sb = new StringBuilder();
        for (char c : arr) if (c != '*') sb.append(c);
        return sb.toString();
    }

    public static void main(String[] args) {
        LC1249_MinRemoveValidParentheses sol = new LC1249_MinRemoveValidParentheses();
        System.out.println(sol.minRemoveToMakeValid("lee(t(c)o)de)")); // lee(t(c)o)de
    }
}
