import java.util.*;

/**
 * Problem: 436. Find Right Interval
 * Difficulty: Medium
 * Category: Array, Binary Search, Sorting
 *
 * Algorithm:
 * Store (start, index) pairs in a TreeMap and query ceilingEntry(end) per interval.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0436_FindRightInterval {
    public int[] findRightInterval(int[][] intervals) {
        TreeMap<Integer, Integer> starts = new TreeMap<>();
        for (int i = 0; i < intervals.length; i++) starts.put(intervals[i][0], i);
        int[] res = new int[intervals.length];
        for (int i = 0; i < intervals.length; i++) {
            Map.Entry<Integer, Integer> e = starts.ceilingEntry(intervals[i][1]);
            res[i] = (e == null) ? -1 : e.getValue();
        }
        return res;
    }

    public static void main(String[] args) {
        LC0436_FindRightInterval sol = new LC0436_FindRightInterval();
        System.out.println(Arrays.toString(sol.findRightInterval(new int[][]{{3,4},{2,3},{1,2}}))); // [-1, 0, 1]
    }
}
