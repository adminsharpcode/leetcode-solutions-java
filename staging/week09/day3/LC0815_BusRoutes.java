import java.util.*;

/**
 * Problem: 815. Bus Routes
 * Difficulty: Hard
 * Category: Array, Hash Table, Breadth-First Search
 *
 * Algorithm:
 * Map stops to route indices and BFS over bus routes taken from source stops until target is reached.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0815_BusRoutes {
    public int numBusesToDestination(int[][] routes, int source, int target) {
        if (source == target) return 0;
        Map<Integer, List<Integer>> stopRoutes = new HashMap<>();
        for (int r = 0; r < routes.length; r++) {
            for (int stop : routes[r]) stopRoutes.computeIfAbsent(stop, k -> new ArrayList<>()).add(r);
        }
        Queue<Integer> q = new LinkedList<>();
        Set<Integer> usedRoutes = new HashSet<>(), seenStops = new HashSet<>();
        q.offer(source); seenStops.add(source);
        int buses = 0;
        while (!q.isEmpty()) {
            buses++;
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                int stop = q.poll();
                for (int r : stopRoutes.getOrDefault(stop, Collections.emptyList())) {
                    if (!usedRoutes.add(r)) continue;
                    for (int nextStop : routes[r]) {
                        if (nextStop == target) return buses;
                        if (seenStops.add(nextStop)) q.offer(nextStop);
                    }
                }
            }
        }
        return -1;
    }

    public static void main(String[] args) {
        LC0815_BusRoutes sol = new LC0815_BusRoutes();
        System.out.println(sol.numBusesToDestination(new int[][]{{1,2,7},{3,6,7}}, 1, 6)); // 2
    }
}
