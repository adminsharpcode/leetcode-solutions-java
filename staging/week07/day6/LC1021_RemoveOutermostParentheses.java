/**
 * Problem: 1021. Remove Outermost Parentheses
 * Difficulty: Easy
 * Category: String, Stack
 *
 * Algorithm:
 * Track balance depth; append '(' only when prior depth > 0 and ')' only when remaining depth > 0.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1021_RemoveOutermostParentheses {
    public String removeOuterParentheses(String s) {
        StringBuilder sb = new StringBuilder();
        int open = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') { if (open++ > 0) sb.append(c); }
            else { if (--open > 0) sb.append(c); }
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC1021_RemoveOutermostParentheses sol = new LC1021_RemoveOutermostParentheses();
        System.out.println(sol.removeOuterParentheses("(()())(())")); // ()()()
    }
}
