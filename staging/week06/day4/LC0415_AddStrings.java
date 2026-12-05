/**
 * Problem: 415. Add Strings
 * Difficulty: Easy
 * Category: Math, String, Simulation
 *
 * Algorithm:
 * Schoolbook digit-by-digit addition backward tracking carry without integer parsing.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(N + M)
 */
public class LC0415_AddStrings {
    public String addStrings(String num1, String num2) {
        StringBuilder sb = new StringBuilder();
        int i = num1.length() - 1, j = num2.length() - 1, carry = 0;
        while (i >= 0 || j >= 0 || carry > 0) {
            int sum = carry;
            if (i >= 0) sum += num1.charAt(i--) - '0';
            if (j >= 0) sum += num2.charAt(j--) - '0';
            sb.append(sum % 10);
            carry = sum / 10;
        }
        return sb.reverse().toString();
    }

    public static void main(String[] args) {
        LC0415_AddStrings sol = new LC0415_AddStrings();
        System.out.println(sol.addStrings("456", "77")); // 533
    }
}
