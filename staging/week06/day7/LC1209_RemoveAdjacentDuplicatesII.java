import java.util.*;

/**
 * Problem: 1209. Remove All Adjacent Duplicates in String II
 * Difficulty: Medium
 * Category: String, Stack
 *
 * Algorithm:
 * Stack of [char, runCount] pairs removing nodes when runCount reaches k.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1209_RemoveAdjacentDuplicatesII {
    public String removeDuplicates(String s, int k) {
        Deque<int[]> stack = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (!stack.isEmpty() && stack.peekLast()[0] == c) {
                if (++stack.peekLast()[1] == k) stack.pollLast();
            } else {
                stack.offerLast(new int[]{c, 1});
            }
        }
        StringBuilder sb = new StringBuilder();
        for (int[] p : stack) {
            for (int i = 0; i < p[1]; i++) sb.append((char) p[0]);
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC1209_RemoveAdjacentDuplicatesII sol = new LC1209_RemoveAdjacentDuplicatesII();
        System.out.println(sol.removeDuplicates("deeedbbcccbdaa", 3)); // aa
    }
}
