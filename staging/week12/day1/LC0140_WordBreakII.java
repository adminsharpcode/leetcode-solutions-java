import java.util.*;

/**
 * Problem: 140. Word Break II
 * Difficulty: Hard
 * Category: Array, Hash Table, String, Dynamic Programming, Backtracking, Trie
 *
 * Algorithm:
 * Memoized top-down DFS constructing sentence suffixes from every matching dictionary prefix.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(N * 2^N)
 */
public class LC0140_WordBreakII {
    public List<String> wordBreak(String s, List<String> wordDict) {
        return dfs(s, 0, new HashSet<>(wordDict), new HashMap<>());
    }

    private List<String> dfs(String s, int idx, Set<String> dict, Map<Integer, List<String>> memo) {
        if (memo.containsKey(idx)) return memo.get(idx);
        List<String> res = new ArrayList<>();
        if (idx == s.length()) { res.add(""); return res; }
        for (int end = idx + 1; end <= s.length(); end++) {
            String w = s.substring(idx, end);
            if (dict.contains(w)) {
                for (String sub : dfs(s, end, dict, memo)) {
                    res.add(sub.isEmpty() ? w : w + " " + sub);
                }
            }
        }
        memo.put(idx, res);
        return res;
    }

    public static void main(String[] args) {
        LC0140_WordBreakII sol = new LC0140_WordBreakII();
        System.out.println(sol.wordBreak("catsanddog", Arrays.asList("cat","cats","and","sand","dog")));
    }
}
