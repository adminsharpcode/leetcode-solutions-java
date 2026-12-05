import java.util.*;

/**
 * Problem: 93. Restore IP Addresses
 * Difficulty: Medium
 * Category: String, Backtracking
 *
 * Algorithm:
 * Backtrack across 4 segments of length 1..3.
 * Prune segments with leading zeros or numeric values exceeding 255.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0093_RestoreIPAddresses {

    public List<String> restoreIpAddresses(String s) {
        List<String> res = new ArrayList<>();
        if (s.length() < 4 || s.length() > 12) return res;
        backtrack(s, 0, 0, new StringBuilder(), res);
        return res;
    }

    private void backtrack(String s, int idx, int parts, StringBuilder path, List<String> res) {
        if (parts == 4) {
            if (idx == s.length()) res.add(path.toString());
            return;
        }
        int savedLen = path.length();
        for (int len = 1; len <= 3 && idx + len <= s.length(); len++) {
            String seg = s.substring(idx, idx + len);
            if ((seg.length() > 1 && seg.charAt(0) == '0') || Integer.parseInt(seg) > 255) continue;
            if (parts > 0) path.append('.');
            path.append(seg);
            backtrack(s, idx + len, parts + 1, path, res);
            path.setLength(savedLen);
        }
    }

    public static void main(String[] args) {
        LC0093_RestoreIPAddresses sol = new LC0093_RestoreIPAddresses();
        System.out.println(sol.restoreIpAddresses("25525511135"));
    }
}
