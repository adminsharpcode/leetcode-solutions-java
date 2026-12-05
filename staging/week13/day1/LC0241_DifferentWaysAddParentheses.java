import java.util.*;

/**
 * Problem: 241. Different Ways to Add Parentheses
 * Difficulty: Medium
 * Category: Math, String, Dynamic Programming, Divide and Conquer, Memoization
 *
 * Algorithm:
 * Divide and conquer splitting expression around every operator '+', '-', '*' and taking Cartesian combination.
 *
 * Time Complexity: O(2^N)
 * Space Complexity: O(2^N)
 */
public class LC0241_DifferentWaysAddParentheses {
    private final Map<String, List<Integer>> memo = new HashMap<>();

    public List<Integer> diffWaysToCompute(String expression) {
        if (memo.containsKey(expression)) return memo.get(expression);
        List<Integer> res = new ArrayList<>();
        for (int i = 0; i < expression.length(); i++) {
            char c = expression.charAt(i);
            if (c == '+' || c == '-' || c == '*') {
                List<Integer> left = diffWaysToCompute(expression.substring(0, i));
                List<Integer> right = diffWaysToCompute(expression.substring(i + 1));
                for (int a : left) {
                    for (int b : right) {
                        res.add(c == '+' ? a + b : (c == '-' ? a - b : a * b));
                    }
                }
            }
        }
        if (res.isEmpty()) res.add(Integer.parseInt(expression));
        memo.put(expression, res);
        return res;
    }

    public static void main(String[] args) {
        LC0241_DifferentWaysAddParentheses sol = new LC0241_DifferentWaysAddParentheses();
        System.out.println(sol.diffWaysToCompute("2*3-4*5"));
    }
}
