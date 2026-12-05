import java.util.*;

/**
 * Problem: 71. Simplify Path
 * Difficulty: Medium
 * Category: String, Stack
 *
 * Algorithm:
 * Split by '/', skip empty and '.', pop stack on '..', and rejoin canonical directory segments.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0071_SimplifyPath {
    public String simplifyPath(String path) {
        Deque<String> st = new ArrayDeque<>();
        for (String seg : path.split("/")) {
            if (seg.equals("..")) { if (!st.isEmpty()) st.pollLast(); }
            else if (!seg.isEmpty() && !seg.equals(".")) st.offerLast(seg);
        }
        return "/" + String.join("/", st);
    }

    public static void main(String[] args) {
        LC0071_SimplifyPath sol = new LC0071_SimplifyPath();
        System.out.println(sol.simplifyPath("/a/./b/../../c/")); // /c
    }
}
