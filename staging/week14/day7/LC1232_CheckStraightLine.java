/**
 * Problem: 1232. Check If It Is a Straight Line
 * Difficulty: Easy
 * Category: Array, Math, Geometry
 *
 * Algorithm:
 * Cross-product collinearity check avoiding division by zero: (y1 - y0)*(xi - x0) == (yi - y0)*(x1 - x0).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1232_CheckStraightLine {
    public boolean checkStraightLine(int[][] coordinates) {
        int x0 = coordinates[0][0], y0 = coordinates[0][1];
        int dx = coordinates[1][0] - x0, dy = coordinates[1][1] - y0;
        for (int i = 2; i < coordinates.length; i++) {
            if ((coordinates[i][1] - y0) * dx != dy * (coordinates[i][0] - x0)) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        LC1232_CheckStraightLine sol = new LC1232_CheckStraightLine();
        System.out.println(sol.checkStraightLine(new int[][]{{1,2},{2,3},{3,4},{4,5}})); // true
    }
}
