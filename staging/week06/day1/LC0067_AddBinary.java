/**
 * Problem: 67. Add Binary
 * Difficulty: Easy
 * Category: Math, String, Bit Manipulation, Simulation
 *
 * Algorithm:
 * Add bits backward from LSB to MSB tracking carry, then reverse StringBuilder.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0067_AddBinary {
    public String addBinary(String a, String b) {
        StringBuilder sb = new StringBuilder();
        int i = a.length() - 1, j = b.length() - 1, carry = 0;
        while (i >= 0 || j >= 0 || carry > 0) {
            int sum = carry;
            if (i >= 0) sum += a.charAt(i--) - '0';
            if (j >= 0) sum += b.charAt(j--) - '0';
            sb.append(sum % 2);
            carry = sum / 2;
        }
        return sb.reverse().toString();
    }

    public static void main(String[] args) {
        LC0067_AddBinary sol = new LC0067_AddBinary();
        System.out.println(sol.addBinary("1010", "1011")); // 10101
    }
}
