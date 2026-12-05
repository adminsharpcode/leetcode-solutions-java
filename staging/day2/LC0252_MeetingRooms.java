import java.util.*;

/**
 * Problem: 252. Meeting Rooms
 * Difficulty: Easy
 * Category: Array, Sorting
 *
 * Algorithm:
 * Sort intervals by start time ascending.
 * Verify every consecutive pair satisfies intervals[i][0] >= intervals[i-1][1].
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0252_MeetingRooms {

    public boolean canAttendMeetings(int[][] intervals) {
        Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]));
        for (int i = 1; i < intervals.length; i++) {
            if (intervals[i][0] < intervals[i - 1][1]) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        LC0252_MeetingRooms sol = new LC0252_MeetingRooms();
        System.out.println(sol.canAttendMeetings(new int[][]{{0,30},{5,10},{15,20}})); // false
        System.out.println(sol.canAttendMeetings(new int[][]{{7,10},{2,4}}));        // true
    }
}
