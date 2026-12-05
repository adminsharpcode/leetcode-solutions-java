import java.util.*;

/**
 * Problem: 282. Expression Add Operators
 * Difficulty: Hard
 * Category: Math, String, Backtracking
 *
 * Algorithm:
 * Backtracking partitioning operand slices (guarding leading zeros) and keeping deferred last product for '*' precedence.
 *
 * Time Complexity: O(4^N)
 * Space Complexity: O(N)
 */
public class LC0282_ExpressionAddOperators {
    public List<String> addOperators(String num, int target) {
        List<String> res = new ArrayList<>();
        dfs(num, target, 0, 0L, 0L, "", res);
        return res;
    }

    private void dfs(String num, int target, int idx, long eval, long mult, String expr, List<String> res) {
        if (idx == num.length()) {
            if (eval == target) res.add(expr);
            return;
        }
        for (int end = idx; end < num.length(); end++) {
            if (end > idx && num.charAt(idx) == '0') break;
            long val = Long.parseLong(num.substring(idx, end + 1));
            String tok = num.substring(idx, end + 1);
            if (idx == 0) {
                dfs(num, target, end + 1, val, val, tok, res);
            } else {
                dfs(num, target, end + 1, eval + val, val, expr + "+" + tok, res);
                dfs(num, target, end + 1, eval - val, -val, expr + "-" + tok, res);
                dfs(num, target, end + 1, eval - mult + mult * val, mult * val, expr + "*" + tok, res);
            }
        }
    }

    public static void main(String[] args) {
        LC0282_ExpressionAddOperators sol = new LC0282_ExpressionAddOperators();
        System.out.println(sol.addOperators("123", 6)); // [1+2+3, 1*2*3]
    }
}
