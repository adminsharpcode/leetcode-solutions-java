/**
 * Problem: 1047. Remove All Adjacent Duplicates In String
 * Difficulty: Easy
 * Category: String, Stack
 *
 * Algorithm:
 * Use StringBuilder as a character stack popping whenever top equals current character.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1047_RemoveAdjacentDuplicates {
    public String removeDuplicates(String s) {
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            int len = sb.length();
            if (len > 0 && sb.charAt(len - 1) == c) sb.deleteCharAt(len - 1);
            else sb.append(c);
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC1047_RemoveAdjacentDuplicates sol = new LC1047_RemoveAdjacentDuplicates();
        System.out.println(sol.removeDuplicates("abbaca")); // ca
    }
}
