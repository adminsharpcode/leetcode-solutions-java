/**
 * Problem: 767. Reorganize String
 * Difficulty: Medium
 * Category: Hash Table, String, Greedy, Sorting, Heap
 *
 * Algorithm:
 * Place the most frequent character at even indices first, then interleave remaining characters into even/odd slots.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0767_ReorganizeString {
    public String reorganizeString(String s) {
        int[] freq = new int[26];
        int maxF = 0, maxChar = 0;
        for (char c : s.toCharArray()) {
            if (++freq[c - 'a'] > maxF) { maxF = freq[c - 'a']; maxChar = c - 'a'; }
        }
        if (maxF > (s.length() + 1) / 2) return "";
        char[] res = new char[s.length()];
        int idx = 0;
        while (freq[maxChar]-- > 0) { res[idx] = (char) ('a' + maxChar); idx += 2; }
        for (int c = 0; c < 26; c++) {
            while (freq[c]-- > 0) {
                if (idx >= res.length) idx = 1;
                res[idx] = (char) ('a' + c);
                idx += 2;
            }
        }
        return new String(res);
    }

    public static void main(String[] args) {
        LC0767_ReorganizeString sol = new LC0767_ReorganizeString();
        System.out.println(sol.reorganizeString("aab")); // aba
    }
}
