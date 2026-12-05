import java.util.*;

/**
 * Problem: 890. Find and Replace Pattern
 * Difficulty: Medium
 * Category: Array, Hash Table, String
 *
 * Algorithm:
 * Verify one-to-one bijection between word characters and pattern characters per candidate.
 *
 * Time Complexity: O(N * L)
 * Space Complexity: O(L)
 */
public class LC0890_FindAndReplacePattern {
    public List<String> findAndReplacePattern(String[] words, String pattern) {
        List<String> res = new ArrayList<>();
        for (String w : words) if (matches(w, pattern)) res.add(w);
        return res;
    }

    private boolean matches(String w, String p) {
        int[] m1 = new int[26], m2 = new int[26];
        for (int i = 0; i < w.length(); i++) {
            int cw = w.charAt(i) - 'a', cp = p.charAt(i) - 'a';
            if (m1[cw] != m2[cp]) return false;
            m1[cw] = m2[cp] = i + 1;
        }
        return true;
    }

    public static void main(String[] args) {
        LC0890_FindAndReplacePattern sol = new LC0890_FindAndReplacePattern();
        System.out.println(sol.findAndReplacePattern(new String[]{"abc","deq","mee","aqq"}, "abb"));
    }
}
