import java.util.*;

/**
 * Problem: 752. Open the Lock
 * Difficulty: Medium
 * Category: Array, Hash Table, String, Breadth-First Search
 *
 * Algorithm:
 * Shortest-path BFS over 4-wheel state space skipping deadends and visited lock states.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0752_OpenTheLock {
    public int openLock(String[] deadends, String target) {
        Set<String> blocked = new HashSet<>(Arrays.asList(deadends));
        if (blocked.contains("0000")) return -1;
        Queue<String> q = new LinkedList<>();
        q.offer("0000"); blocked.add("0000");
        int turns = 0;
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                String cur = q.poll();
                if (cur.equals(target)) return turns;
                char[] arr = cur.toCharArray();
                for (int w = 0; w < 4; w++) {
                    char orig = arr[w];
                    for (int delta : new int[]{-1, 1}) {
                        arr[w] = (char) ('0' + (orig - '0' + delta + 10) % 10);
                        String next = new String(arr);
                        if (blocked.add(next)) q.offer(next);
                    }
                    arr[w] = orig;
                }
            }
            turns++;
        }
        return -1;
    }

    public static void main(String[] args) {
        LC0752_OpenTheLock sol = new LC0752_OpenTheLock();
        System.out.println(sol.openLock(new String[]{"8888"}, "0009")); // 1
    }
}
