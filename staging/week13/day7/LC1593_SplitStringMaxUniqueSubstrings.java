import java.util.*;

/**
 * Problem: 1593. Split a String Into the Max Number of Unique Substrings
 * Difficulty: Medium
 * Category: Hash Table, String, Backtracking
 *
 * Algorithm:
 * DFS backtracking with branch-and-bound pruning when cur.size() + remainingChars <= best.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(N)
 */
public class LC1593_SplitStringMaxUniqueSubstrings {
    private int best = 0;

    public int maxUniqueSplit(String s) {
        best = 0;
        dfs(s, 0, new HashSet<>());
        return best;
    }

    private void dfs(String s, int idx, Set<String> seen) {
        if (seen.size() + (s.length() - idx) <= best) return;
        if (idx == s.length()) { best = Math.max(best, seen.size()); return; }
        for (int end = idx + 1; end <= s.length(); end++) {
            String sub = s.substring(idx, end);
            if (seen.add(sub)) {
                dfs(s, end, seen);
                seen.remove(sub);
            }
        }
    }

    public static void main(String[] args) {
        LC1593_SplitStringMaxUniqueSubstrings sol = new LC1593_SplitStringMaxUniqueSubstrings();
        System.out.println(sol.maxUniqueSplit("ababccc")); // 5
    }
}
