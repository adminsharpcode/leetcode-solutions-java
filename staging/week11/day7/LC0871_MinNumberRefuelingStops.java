import java.util.*;

/**
 * Problem: 871. Minimum Number of Refueling Stops
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Greedy, Heap
 *
 * Algorithm:
 * Track fuel reachable stations inside a max-heap and greedily refuel the highest available tank whenever out of fuel.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0871_MinNumberRefuelingStops {
    public int minRefuelStops(int target, int startFuel, int[][] stations) {
        PriorityQueue<Integer> pq = new PriorityQueue<>(Collections.reverseOrder());
        int fuel = startFuel, i = 0, stops = 0;
        while (fuel < target) {
            while (i < stations.length && stations[i][0] <= fuel) pq.offer(stations[i++][1]);
            if (pq.isEmpty()) return -1;
            fuel += pq.poll();
            stops++;
        }
        return stops;
    }

    public static void main(String[] args) {
        LC0871_MinNumberRefuelingStops sol = new LC0871_MinNumberRefuelingStops();
        System.out.println(sol.minRefuelStops(100, 10, new int[][]{{10,60},{20,30},{30,30},{60,40}})); // 2
    }
}
