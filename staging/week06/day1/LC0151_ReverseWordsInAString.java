/**
 * Problem: 151. Reverse Words in a String
 * Difficulty: Medium
 * Category: Two Pointers, String
 *
 * Algorithm:
 * Scan tokens backward from end of string skipping whitespace and appending space-delimited words.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0151_ReverseWordsInAString {
    public String reverseWords(String s) {
        StringBuilder sb = new StringBuilder();
        int i = s.length() - 1;
        while (i >= 0) {
            while (i >= 0 && s.charAt(i) == ' ') i--;
            if (i < 0) break;
            int end = i;
            while (i >= 0 && s.charAt(i) != ' ') i--;
            if (sb.length() > 0) sb.append(' ');
            sb.append(s, i + 1, end + 1);
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC0151_ReverseWordsInAString sol = new LC0151_ReverseWordsInAString();
        System.out.println(sol.reverseWords("  the sky is blue  "));
    }
}
