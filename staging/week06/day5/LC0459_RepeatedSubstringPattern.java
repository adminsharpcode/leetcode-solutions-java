/**
 * Problem: 459. Repeated Substring Pattern
 * Difficulty: Easy
 * Category: String, String Matching
 *
 * Algorithm:
 * A string is periodic iff it appears inside (s + s) with the first and last characters removed.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0459_RepeatedSubstringPattern {
    public boolean repeatedSubstringPattern(String s) {
        String doubled = s + s;
        return doubled.substring(1, doubled.length() - 1).contains(s);
    }

    public static void main(String[] args) {
        LC0459_RepeatedSubstringPattern sol = new LC0459_RepeatedSubstringPattern();
        System.out.println(sol.repeatedSubstringPattern("abab")); // true
    }
}
