import java.util.*;

/**
 * Problem: 149. Max Points on a Line
 * Difficulty: Hard
 * Category: Array, Hash Table, Math, Geometry
 *
 * Algorithm:
 * Fix anchor point i and normalize rational slope fractions (dy / g, dx / g) into HashMap to count collinear points.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC0149_MaxPointsOnALine {
    public int maxPoints(int[][] points) {
        int n = points.length;
        if (n <= 2) return n;
        int best = 2;
        for (int i = 0; i < n; i++) {
            Map<String, Integer> slopes = new HashMap<>();
            for (int j = i + 1; j < n; j++) {
                int dx = points[j][0] - points[i][0], dy = points[j][1] - points[i][1];
                int g = gcd(Math.abs(dx), Math.abs(dy));
                dx /= g; dy /= g;
                if (dx < 0 || (dx == 0 && dy < 0)) { dx = -dx; dy = -dy; }
                String key = dy + "/" + dx;
                best = Math.max(best, slopes.merge(key, 1, Integer::sum) + 1);
            }
        }
        return best;
    }

    private int gcd(int a, int b) { return b == 0 ? a : gcd(b, a % b); }

    public static void main(String[] args) {
        LC0149_MaxPointsOnALine sol = new LC0149_MaxPointsOnALine();
        System.out.println(sol.maxPoints(new int[][]{{1,1},{2,2},{3,3}})); // 3
    }
}
