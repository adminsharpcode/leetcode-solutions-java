/**
 * Problem: 520. Detect Capital
 * Difficulty: Easy
 * Category: String
 *
 * Algorithm:
 * Count uppercase characters; valid iff count is 0, word length, or 1 at index 0.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0520_DetectCapital {
    public boolean detectCapitalUse(String word) {
        int upper = 0;
        for (char c : word.toCharArray()) {
            if (Character.isUpperCase(c)) upper++;
        }
        return upper == 0 || upper == word.length() || (upper == 1 && Character.isUpperCase(word.charAt(0)));
    }

    public static void main(String[] args) {
        LC0520_DetectCapital sol = new LC0520_DetectCapital();
        System.out.println(sol.detectCapitalUse("Google")); // true
    }
}
