import java.util.*;

/**
 * Problem: 1002. Find Common Characters
 * Difficulty: Easy
 * Category: Array, Hash Table, String
 *
 * Algorithm:
 * Take coordinate-wise minimum character frequencies across every word in words.
 *
 * Time Complexity: O(N * L)
 * Space Complexity: O(1)
 */
public class LC1002_FindCommonCharacters {
    public List<String> commonChars(String[] words) {
        int[] minFreq = new int[26];
        Arrays.fill(minFreq, Integer.MAX_VALUE);
        for (String w : words) {
            int[] cur = new int[26];
            for (char c : w.toCharArray()) cur[c - 'a']++;
            for (int i = 0; i < 26; i++) minFreq[i] = Math.min(minFreq[i], cur[i]);
        }
        List<String> res = new ArrayList<>();
        for (int i = 0; i < 26; i++) {
            for (int k = 0; k < minFreq[i]; k++) res.add(String.valueOf((char) ('a' + i)));
        }
        return res;
    }

    public static void main(String[] args) {
        LC1002_FindCommonCharacters sol = new LC1002_FindCommonCharacters();
        System.out.println(sol.commonChars(new String[]{"bella","label","roller"})); // [e, l, l]
    }
}
