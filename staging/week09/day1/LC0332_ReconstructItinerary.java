import java.util.*;

/**
 * Problem: 332. Reconstruct Itinerary
 * Difficulty: Hard
 * Category: Depth-First Search, Graph, Eulerian Circuit
 *
 * Algorithm:
 * Hierholzer's Eulerian path DFS consuming lexicographically smallest outgoing edges via PriorityQueue.
 *
 * Time Complexity: O(E log E)
 * Space Complexity: O(V + E)
 */
public class LC0332_ReconstructItinerary {
    public List<String> findItinerary(List<List<String>> tickets) {
        Map<String, PriorityQueue<String>> graph = new HashMap<>();
        for (List<String> t : tickets) graph.computeIfAbsent(t.get(0), k -> new PriorityQueue<>()).offer(t.get(1));
        LinkedList<String> route = new LinkedList<>();
        dfs("JFK", graph, route);
        return route;
    }

    private void dfs(String u, Map<String, PriorityQueue<String>> g, LinkedList<String> route) {
        PriorityQueue<String> pq = g.get(u);
        while (pq != null && !pq.isEmpty()) dfs(pq.poll(), g, route);
        route.addFirst(u);
    }

    public static void main(String[] args) {
        LC0332_ReconstructItinerary sol = new LC0332_ReconstructItinerary();
        System.out.println(sol.findItinerary(Arrays.asList(Arrays.asList("JFK","SFO"), Arrays.asList("SFO","ATL"))));
    }
}
