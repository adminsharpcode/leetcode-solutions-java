/**
 * Problem: 306. Additive Number
 * Difficulty: Medium
 * Category: String, Backtracking
 *
 * Algorithm:
 * Enumerate first two numbers (no leading zeros) using BigInteger-free long / string addition, then verify Fibonacci sequence to end.
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N)
 */
public class LC0306_AdditiveNumber {
    public boolean isAdditiveNumber(String num) {
        int n = num.length();
        for (int i = 1; i <= n / 2; i++) {
            if (num.charAt(0) == '0' && i > 1) break;
            for (int j = 1; Math.max(i, j) <= n - i - j; j++) {
                if (num.charAt(i) == '0' && j > 1) break;
                if (check(num.substring(0, i), num.substring(i, i + j), num, i + j)) return true;
            }
        }
        return false;
    }

    private boolean check(String a, String b, String num, int idx) {
        while (idx < num.length()) {
            String sum = addStr(a, b);
            if (!num.startsWith(sum, idx)) return false;
            idx += sum.length();
            a = b; b = sum;
        }
        return true;
    }

    private String addStr(String a, String b) {
        StringBuilder sb = new StringBuilder();
        int i = a.length() - 1, j = b.length() - 1, c = 0;
        while (i >= 0 || j >= 0 || c > 0) {
            int s = c + (i >= 0 ? a.charAt(i--) - '0' : 0) + (j >= 0 ? b.charAt(j--) - '0' : 0);
            sb.append(s % 10); c = s / 10;
        }
        return sb.reverse().toString();
    }

    public static void main(String[] args) {
        LC0306_AdditiveNumber sol = new LC0306_AdditiveNumber();
        System.out.println(sol.isAdditiveNumber("199100199")); // true
    }
}
