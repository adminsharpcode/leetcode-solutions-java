import java.util.*;

/**
 * Problem: 787. Cheapest Flights Within K Stops
 * Difficulty: Medium
 * Category: Dynamic Programming, Depth-First Search, Breadth-First Search, Graph, Shortest Path
 *
 * Algorithm:
 * Bellman-Ford relaxed for k + 1 edges using previous-round copy of distances.
 * Guarantees at most k intermediate stops.
 *
 * Time Complexity: O(K * E)
 * Space Complexity: O(V)
 */
public class LC0787_CheapestFlightsWithinKStops {

    public int findCheapestPrice(int n, int[][] flights, int src, int dst, int k) {
        int[] dist = new int[n];
        Arrays.fill(dist, Integer.MAX_VALUE);
        dist[src] = 0;

        for (int i = 0; i <= k; i++) {
            int[] next = dist.clone();
            for (int[] f : flights) {
                if (dist[f[0]] != Integer.MAX_VALUE) {
                    next[f[1]] = Math.min(next[f[1]], dist[f[0]] + f[2]);
                }
            }
            dist = next;
        }
        return dist[dst] == Integer.MAX_VALUE ? -1 : dist[dst];
    }

    public static void main(String[] args) {
        LC0787_CheapestFlightsWithinKStops sol = new LC0787_CheapestFlightsWithinKStops();
        int[][] flights = {{0,1,100},{1,2,100},{2,0,100},{1,3,600},{2,3,200}};
        System.out.println(sol.findCheapestPrice(4, flights, 0, 3, 1)); // 700
    }
}
