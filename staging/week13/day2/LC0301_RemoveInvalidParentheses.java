import java.util.*;

/**
 * Problem: 301. Remove Invalid Parentheses
 * Difficulty: Hard
 * Category: String, Backtracking, Breadth-First Search
 *
 * Algorithm:
 * Level-by-level BFS deleting one parenthesis at a time until the first valid level is discovered.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(2^N)
 */
public class LC0301_RemoveInvalidParentheses {
    public List<String> removeInvalidParentheses(String s) {
        List<String> res = new ArrayList<>();
        Set<String> vis = new HashSet<>();
        Queue<String> q = new LinkedList<>();
        q.offer(s); vis.add(s);
        boolean found = false;
        while (!q.isEmpty() && !found) {
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                String cur = q.poll();
                if (isValid(cur)) { res.add(cur); found = true; }
                if (found) continue;
                for (int j = 0; j < cur.length(); j++) {
                    char c = cur.charAt(j);
                    if (c != '(' && c != ')') continue;
                    String next = cur.substring(0, j) + cur.substring(j + 1);
                    if (vis.add(next)) q.offer(next);
                }
            }
        }
        return res;
    }

    private boolean isValid(String s) {
        int bal = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') bal++;
            else if (c == ')' && --bal < 0) return false;
        }
        return bal == 0;
    }

    public static void main(String[] args) {
        LC0301_RemoveInvalidParentheses sol = new LC0301_RemoveInvalidParentheses();
        System.out.println(sol.removeInvalidParentheses("()())()"));
    }
}
