import java.util.*;

/**
 * Problem: 1405. Longest Happy String
 * Difficulty: Medium
 * Category: String, Greedy, Heap
 *
 * Algorithm:
 * Max-heap always emits the highest-count letter unless trailing two characters match it, using second-best otherwise.
 *
 * Time Complexity: O(A + B + C)
 * Space Complexity: O(1)
 */
public class LC1405_LongestHappyString {
    public String longestDiverseString(int a, int b, int c) {
        PriorityQueue<int[]> pq = new PriorityQueue<>((x, y) -> y[0] - x[0]);
        if (a > 0) pq.offer(new int[]{a, 'a'});
        if (b > 0) pq.offer(new int[]{b, 'b'});
        if (c > 0) pq.offer(new int[]{c, 'c'});
        StringBuilder sb = new StringBuilder();
        while (!pq.isEmpty()) {
            int[] first = pq.poll();
            int len = sb.length();
            if (len >= 2 && sb.charAt(len - 1) == first[1] && sb.charAt(len - 2) == first[1]) {
                if (pq.isEmpty()) break;
                int[] second = pq.poll();
                sb.append((char) second[1]);
                if (--second[0] > 0) pq.offer(second);
                pq.offer(first);
            } else {
                sb.append((char) first[1]);
                if (--first[0] > 0) pq.offer(first);
            }
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC1405_LongestHappyString sol = new LC1405_LongestHappyString();
        System.out.println(sol.longestDiverseString(1, 1, 7)); // ccaccbcc
    }
}
