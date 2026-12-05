/**
 * Problem: 227. Basic Calculator II
 * Difficulty: Medium
 * Category: Math, String, Stack
 *
 * Algorithm:
 * O(1)-space evaluation keeping running total plus last deferred term for immediate '*' and '/' precedence.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0227_BasicCalculatorII {
    public int calculate(String s) {
        int res = 0, last = 0, num = 0; char op = '+';
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (Character.isDigit(c)) num = num * 10 + (c - '0');
            if ((!Character.isDigit(c) && c != ' ') || i == s.length() - 1) {
                if (op == '+') { res += last; last = num; }
                else if (op == '-') { res += last; last = -num; }
                else if (op == '*') last *= num;
                else if (op == '/') last /= num;
                op = c; num = 0;
            }
        }
        return res + last;
    }

    public static void main(String[] args) {
        LC0227_BasicCalculatorII sol = new LC0227_BasicCalculatorII();
        System.out.println(sol.calculate("3+2*2")); // 7
    }
}
