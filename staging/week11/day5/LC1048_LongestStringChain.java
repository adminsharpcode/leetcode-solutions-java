import java.util.*;

/**
 * Problem: 1048. Longest String Chain
 * Difficulty: Medium
 * Category: Array, Hash Table, Two Pointers, String, Dynamic Programming
 *
 * Algorithm:
 * Sort words by length ascending and query each single-character deletion predecessor in a DP HashMap.
 *
 * Time Complexity: O(N * L^2)
 * Space Complexity: O(N * L)
 */
public class LC1048_LongestStringChain {
    public int longestStrChain(String[] words) {
        Arrays.sort(words, Comparator.comparingInt(String::length));
        Map<String, Integer> dp = new HashMap<>();
        int best = 1;
        for (String w : words) {
            int len = 1;
            for (int i = 0; i < w.length(); i++) {
                String prev = w.substring(0, i) + w.substring(i + 1);
                len = Math.max(len, dp.getOrDefault(prev, 0) + 1);
            }
            dp.put(w, len);
            best = Math.max(best, len);
        }
        return best;
    }

    public static void main(String[] args) {
        LC1048_LongestStringChain sol = new LC1048_LongestStringChain();
        System.out.println(sol.longestStrChain(new String[]{"a","b","ba","bca","bda","bdca"})); // 4
    }
}
