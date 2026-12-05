import java.util.*;

/**
 * Problem: 1353. Maximum Number of Events That Can Be Attended
 * Difficulty: Medium
 * Category: Array, Greedy, Sorting, Heap
 *
 * Algorithm:
 * Sort events by start day; on each active day add newly available ends to min-heap, purge expired, and attend earliest deadline.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC1353_MaxNumberOfEventsAttended {
    public int maxEvents(int[][] events) {
        Arrays.sort(events, Comparator.comparingInt(a -> a[0]));
        PriorityQueue<Integer> pq = new PriorityQueue<>();
        int i = 0, day = 0, attended = 0, n = events.length;
        while (i < n || !pq.isEmpty()) {
            if (pq.isEmpty()) day = events[i][0];
            while (i < n && events[i][0] <= day) pq.offer(events[i++][1]);
            while (!pq.isEmpty() && pq.peek() < day) pq.poll();
            if (!pq.isEmpty()) { pq.poll(); attended++; day++; }
        }
        return attended;
    }

    public static void main(String[] args) {
        LC1353_MaxNumberOfEventsAttended sol = new LC1353_MaxNumberOfEventsAttended();
        System.out.println(sol.maxEvents(new int[][]{{1,2},{2,3},{3,4}})); // 3
    }
}
