/**
 * Problem: 1614. Maximum Nesting Depth of the Parentheses
 * Difficulty: Easy
 * Category: String, Stack
 *
 * Algorithm:
 * Maintain active parenthesis nesting counter recording peak depth.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1614_MaxNestingDepthParentheses {
    public int maxDepth(String s) {
        int cur = 0, best = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') best = Math.max(best, ++cur);
            else if (c == ')') cur--;
        }
        return best;
    }

    public static void main(String[] args) {
        LC1614_MaxNestingDepthParentheses sol = new LC1614_MaxNestingDepthParentheses();
        System.out.println(sol.maxDepth("(1+(2*3)+((8)/4))+1")); // 3
    }
}
