import java.util.*;

/**
 * Problem: 224. Basic Calculator
 * Difficulty: Hard
 * Category: Math, String, Stack, Recursion
 *
 * Algorithm:
 * Track running result and sign; push both on '(' and restore/combine on ')' with nested expression evaluation.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0224_BasicCalculator {
    public int calculate(String s) {
        Deque<Integer> st = new ArrayDeque<>();
        int res = 0, num = 0, sign = 1;
        for (char c : s.toCharArray()) {
            if (Character.isDigit(c)) num = num * 10 + (c - '0');
            else if (c == '+') { res += sign * num; num = 0; sign = 1; }
            else if (c == '-') { res += sign * num; num = 0; sign = -1; }
            else if (c == '(') { st.push(res); st.push(sign); res = 0; sign = 1; }
            else if (c == ')') { res += sign * num; num = 0; res *= st.pop(); res += st.pop(); }
        }
        return res + sign * num;
    }

    public static void main(String[] args) {
        LC0224_BasicCalculator sol = new LC0224_BasicCalculator();
        System.out.println(sol.calculate("(1+(4+5+2)-3)+(6+8)")); // 23
    }
}
