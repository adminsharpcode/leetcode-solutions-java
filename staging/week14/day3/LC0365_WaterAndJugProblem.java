/**
 * Problem: 365. Water and Jug Problem
 * Difficulty: Medium
 * Category: Math, Depth-First Search, Breadth-First Search
 *
 * Algorithm:
 * Bezout's identity confirms target is measurable iff target <= x + y and target % gcd(x, y) == 0.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0365_WaterAndJugProblem {
    public boolean canMeasureWater(int x, int y, int target) {
        if (target == 0) return true;
        if (x + y < target) return false;
        return target % gcd(x, y) == 0;
    }

    private int gcd(int a, int b) { return b == 0 ? a : gcd(b, a % b); }

    public static void main(String[] args) {
        LC0365_WaterAndJugProblem sol = new LC0365_WaterAndJugProblem();
        System.out.println(sol.canMeasureWater(3, 5, 4)); // true
    }
}
