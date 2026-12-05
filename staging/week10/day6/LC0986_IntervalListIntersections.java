import java.util.*;

/**
 * Problem: 986. Interval List Intersections
 * Difficulty: Medium
 * Category: Array, Two Pointers
 *
 * Algorithm:
 * Two pointers advance across sorted interval lists emitting [max(start), min(end)] whenever non-empty.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(N + M)
 */
public class LC0986_IntervalListIntersections {
    public int[][] intervalIntersection(int[][] firstList, int[][] secondList) {
        List<int[]> res = new ArrayList<>();
        int i = 0, j = 0;
        while (i < firstList.length && j < secondList.length) {
            int lo = Math.max(firstList[i][0], secondList[j][0]);
            int hi = Math.min(firstList[i][1], secondList[j][1]);
            if (lo <= hi) res.add(new int[]{lo, hi});
            if (firstList[i][1] < secondList[j][1]) i++;
            else j++;
        }
        return res.toArray(new int[res.size()][]);
    }

    public static void main(String[] args) {
        LC0986_IntervalListIntersections sol = new LC0986_IntervalListIntersections();
        System.out.println(Arrays.deepToString(sol.intervalIntersection(new int[][]{{0,2},{5,10}}, new int[][]{{1,5},{8,12}})));
    }
}
