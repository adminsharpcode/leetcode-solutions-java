import java.util.*;

/**
 * Problem: 853. Car Fleet
 * Difficulty: Medium
 * Category: Array, Stack, Sorting, Monotonic Stack
 *
 * Algorithm:
 * Sort cars by starting position descending; a car forms a new fleet iff arrival time exceeds trailing fleet's max time.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0853_CarFleet {
    public int carFleet(int target, int[] position, int[] speed) {
        int n = position.length;
        double[][] cars = new double[n][2];
        for (int i = 0; i < n; i++) cars[i] = new double[]{position[i], (double) (target - position[i]) / speed[i]};
        Arrays.sort(cars, (a, b) -> Double.compare(b[0], a[0]));
        int fleets = 0; double maxTime = 0;
        for (double[] car : cars) {
            if (car[1] > maxTime) { fleets++; maxTime = car[1]; }
        }
        return fleets;
    }

    public static void main(String[] args) {
        LC0853_CarFleet sol = new LC0853_CarFleet();
        System.out.println(sol.carFleet(12, new int[]{10,8,0,5,3}, new int[]{2,4,1,1,3})); // 3
    }
}
