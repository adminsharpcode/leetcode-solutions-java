import java.util.*;

/**
 * Problem: 452. Minimum Number of Arrows to Burst Balloons
 * Difficulty: Medium
 * Category: Array, Greedy, Sorting
 *
 * Algorithm:
 * Sort intervals by right endpoint using Integer.compare to avoid integer subtraction overflow.
 * Shoot greedily at current end; increment arrows only when next start > current arrow position.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0452_MinArrowsBurstBalloons {

    public int findMinArrowShots(int[][] points) {
        if (points.length == 0) return 0;
        Arrays.sort(points, (a, b) -> Integer.compare(a[1], b[1]));

        int arrows = 1;
        int arrowPos = points[0][1];
        for (int i = 1; i < points.length; i++) {
            if (points[i][0] > arrowPos) {
                arrows++;
                arrowPos = points[i][1];
            }
        }
        return arrows;
    }

    public static void main(String[] args) {
        LC0452_MinArrowsBurstBalloons sol = new LC0452_MinArrowsBurstBalloons();
        System.out.println(sol.findMinArrowShots(new int[][]{{10,16},{2,8},{1,6},{7,12}})); // 2
    }
}
