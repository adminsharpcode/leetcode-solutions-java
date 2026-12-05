/**
 * Problem: 856. Score of Parentheses
 * Difficulty: Medium
 * Category: String, Stack
 *
 * Algorithm:
 * Count nesting depth; each leaf pair "()" contributes 2^(depth) directly to total score in O(1) space.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0856_ScoreOfParentheses {
    public int scoreOfParentheses(String s) {
        int score = 0, depth = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '(') depth++;
            else {
                depth--;
                if (s.charAt(i - 1) == '(') score += 1 << depth;
            }
        }
        return score;
    }

    public static void main(String[] args) {
        LC0856_ScoreOfParentheses sol = new LC0856_ScoreOfParentheses();
        System.out.println(sol.scoreOfParentheses("(()(()))")); // 6
    }
}
