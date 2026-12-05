import java.util.*;

/**
 * Problem: 320. Generalized Abbreviation
 * Difficulty: Medium
 * Category: String, Backtracking, Bit Manipulation
 *
 * Algorithm:
 * Binary backtracking branching on each character to either increment abbreviation count or flush count and emit char.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(N)
 */
public class LC0320_GeneralizedAbbreviation {
    public List<String> generateAbbreviations(String word) {
        List<String> res = new ArrayList<>();
        dfs(word, 0, 0, new StringBuilder(), res);
        return res;
    }

    private void dfs(String w, int idx, int count, StringBuilder sb, List<String> res) {
        int len = sb.length();
        if (idx == w.length()) {
            if (count > 0) sb.append(count);
            res.add(sb.toString());
        } else {
            dfs(w, idx + 1, count + 1, sb, res);
            if (count > 0) sb.append(count);
            sb.append(w.charAt(idx));
            dfs(w, idx + 1, 0, sb, res);
        }
        sb.setLength(len);
    }

    public static void main(String[] args) {
        LC0320_GeneralizedAbbreviation sol = new LC0320_GeneralizedAbbreviation();
        System.out.println(sol.generateAbbreviations("word").size()); // 16
    }
}
