import java.util.*;

/**
 * Problem: 1288. Remove Covered Intervals
 * Difficulty: Medium
 * Category: Array, Sorting
 *
 * Algorithm:
 * Sort start ascending and end descending; increment surviving interval count only when right > maxEnd.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC1288_RemoveCoveredIntervals {
    public int removeCoveredIntervals(int[][] intervals) {
        Arrays.sort(intervals, (a, b) -> a[0] != b[0] ? a[0] - b[0] : b[1] - a[1]);
        int count = 0, maxEnd = 0;
        for (int[] iv : intervals) {
            if (iv[1] > maxEnd) { count++; maxEnd = iv[1]; }
        }
        return count;
    }

    public static void main(String[] args) {
        LC1288_RemoveCoveredIntervals sol = new LC1288_RemoveCoveredIntervals();
        System.out.println(sol.removeCoveredIntervals(new int[][]{{1,4},{3,6},{2,8}})); // 2
    }
}
