import java.util.*;

/**
 * Problem: 253. Meeting Rooms II
 * Difficulty: Medium
 * Category: Array, Two Pointers, Greedy, Sorting, Heap
 *
 * Algorithm:
 * Sort intervals by start time. Use a min-heap storing meeting end times.
 * Reuse earliest finishing room if end <= next start; heap size equals minimum rooms needed.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0253_MeetingRoomsII {

    public int minMeetingRooms(int[][] intervals) {
        if (intervals.length == 0) return 0;
        Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]));
        PriorityQueue<Integer> minHeap = new PriorityQueue<>();

        for (int[] iv : intervals) {
            if (!minHeap.isEmpty() && minHeap.peek() <= iv[0]) {
                minHeap.poll();
            }
            minHeap.offer(iv[1]);
        }
        return minHeap.size();
    }

    public static void main(String[] args) {
        LC0253_MeetingRoomsII sol = new LC0253_MeetingRoomsII();
        System.out.println(sol.minMeetingRooms(new int[][]{{0,30},{5,10},{15,20}})); // 2
    }
}
