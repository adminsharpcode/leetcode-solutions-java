import java.util.*;

/**
 * Problem: 131. Palindrome Partitioning
 * Difficulty: Medium
 * Category: String, Dynamic Programming, Backtracking
 *
 * Algorithm:
 * DFS backtracking from index start; explore all end >= start where s[start..end] is a palindrome.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(N)
 */
public class LC0131_PalindromePartitioning {

    public List<List<String>> partition(String s) {
        List<List<String>> res = new ArrayList<>();
        backtrack(s, 0, new ArrayList<>(), res);
        return res;
    }

    private void backtrack(String s, int start, List<String> cur, List<List<String>> res) {
        if (start == s.length()) {
            res.add(new ArrayList<>(cur));
            return;
        }
        for (int end = start; end < s.length(); end++) {
            if (isPalin(s, start, end)) {
                cur.add(s.substring(start, end + 1));
                backtrack(s, end + 1, cur, res);
                cur.remove(cur.size() - 1);
            }
        }
    }

    private boolean isPalin(String s, int l, int r) {
        while (l < r) if (s.charAt(l++) != s.charAt(r--)) return false;
        return true;
    }

    public static void main(String[] args) {
        LC0131_PalindromePartitioning sol = new LC0131_PalindromePartitioning();
        System.out.println(sol.partition("aab"));
    }
}
