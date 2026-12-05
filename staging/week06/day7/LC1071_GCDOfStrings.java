/**
 * Problem: 1071. Greatest Common Divisor of Strings
 * Difficulty: Easy
 * Category: Math, String
 *
 * Algorithm:
 * Common divisor exists iff str1 + str2 equals str2 + str1; prefix length is gcd(len1, len2).
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(N + M)
 */
public class LC1071_GCDOfStrings {
    public String gcdOfStrings(String str1, String str2) {
        if (!(str1 + str2).equals(str2 + str1)) return "";
        return str1.substring(0, gcd(str1.length(), str2.length()));
    }

    private int gcd(int a, int b) {
        return b == 0 ? a : gcd(b, a % b);
    }

    public static void main(String[] args) {
        LC1071_GCDOfStrings sol = new LC1071_GCDOfStrings();
        System.out.println(sol.gcdOfStrings("ABABAB", "ABAB")); // AB
    }
}
