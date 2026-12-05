/**
 * Problem: 921. Minimum Add to Make Parentheses Valid
 * Difficulty: Medium
 * Category: String, Stack, Greedy
 *
 * Algorithm:
 * Track unmatched '(' count and unmatched ')' additions needed in O(1) space.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0921_MinAddValidParentheses {
    public int minAddToMakeValid(String s) {
        int open = 0, add = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') open++;
            else if (open > 0) open--;
            else add++;
        }
        return open + add;
    }

    public static void main(String[] args) {
        LC0921_MinAddValidParentheses sol = new LC0921_MinAddValidParentheses();
        System.out.println(sol.minAddToMakeValid("(((")); // 3
    }
}
