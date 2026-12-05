import java.util.*;

/**
 * Problem: 68. Text Justification
 * Difficulty: Hard
 * Category: Array, String, Simulation
 *
 * Algorithm:
 * Greedily pack words per line up to maxWidth; distribute spaces evenly with remainder left-biased except on last line.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0068_TextJustification {
    public List<String> fullJustify(String[] words, int maxWidth) {
        List<String> res = new ArrayList<>();
        int i = 0;
        while (i < words.length) {
            int j = i + 1, lineLen = words[i].length();
            while (j < words.length && lineLen + 1 + words[j].length() <= maxWidth) {
                lineLen += 1 + words[j++].length();
            }
            int gaps = j - i - 1;
            StringBuilder sb = new StringBuilder();
            if (j == words.length || gaps == 0) {
                for (int k = i; k < j; k++) {
                    if (k > i) sb.append(' ');
                    sb.append(words[k]);
                }
                while (sb.length() < maxWidth) sb.append(' ');
            } else {
                int totalChars = 0;
                for (int k = i; k < j; k++) totalChars += words[k].length();
                int spaces = maxWidth - totalChars;
                int base = spaces / gaps, extra = spaces % gaps;
                for (int k = i; k < j; k++) {
                    sb.append(words[k]);
                    if (k < j - 1) {
                        int sp = base + (k - i < extra ? 1 : 0);
                        for (int s = 0; s < sp; s++) sb.append(' ');
                    }
                }
            }
            res.add(sb.toString());
            i = j;
        }
        return res;
    }

    public static void main(String[] args) {
        LC0068_TextJustification sol = new LC0068_TextJustification();
        System.out.println(sol.fullJustify(new String[]{"This","is","an","example","of","text"}, 16));
    }
}
