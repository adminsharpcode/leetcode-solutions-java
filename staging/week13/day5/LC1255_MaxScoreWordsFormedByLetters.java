/**
 * Problem: 1255. Maximum Score Words Formed by Letters
 * Difficulty: Hard
 * Category: Array, String, Dynamic Programming, Backtracking, Bit Manipulation
 *
 * Algorithm:
 * Backtracking over subset of words tracking available character inventory and picking highest valid word score sum.
 *
 * Time Complexity: O(2^W * L)
 * Space Complexity: O(W)
 */
public class LC1255_MaxScoreWordsFormedByLetters {
    public int maxScoreWords(String[] words, char[] letters, int[] score) {
        int[] avail = new int[26];
        for (char c : letters) avail[c - 'a']++;
        return dfs(words, 0, avail, score);
    }

    private int dfs(String[] words, int idx, int[] avail, int[] score) {
        if (idx == words.length) return 0;
        int skip = dfs(words, idx + 1, avail, score);
        int gain = 0; boolean ok = true;
        for (char c : words[idx].toCharArray()) {
            if (--avail[c - 'a'] < 0) ok = false;
            gain += score[c - 'a'];
        }
        int take = ok ? gain + dfs(words, idx + 1, avail, score) : 0;
        for (char c : words[idx].toCharArray()) avail[c - 'a']++;
        return Math.max(skip, take);
    }

    public static void main(String[] args) {
        LC1255_MaxScoreWordsFormedByLetters sol = new LC1255_MaxScoreWordsFormedByLetters();
        int[] sc = {1,0,9,5,0,0,3,0,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0,0,0};
        System.out.println(sol.maxScoreWords(new String[]{"dog","cat","dad","good"}, new char[]{'a','a','c','d','d','d','g','o','o'}, sc)); // 23
    }
}
