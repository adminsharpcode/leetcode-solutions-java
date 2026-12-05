import java.util.*;

/**
 * Problem: 1514. Path with Maximum Probability
 * Difficulty: Medium
 * Category: Array, Graph, Heap, Shortest Path
 *
 * Algorithm:
 * Max-heap Dijkstra relaxing path probability product prob[v] = max(prob[v], prob[u] * edgeProb).
 *
 * Time Complexity: O(E log V)
 * Space Complexity: O(V + E)
 */
public class LC1514_PathWithMaxProbability {
    private static class Edge { int to; double p; Edge(int t, double pr){to=t;p=pr;} }

    public double maxProbability(int n, int[][] edges, double[] succProb, int start_node, int end_node) {
        List<List<Edge>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int i = 0; i < edges.length; i++) {
            adj.get(edges[i][0]).add(new Edge(edges[i][1], succProb[i]));
            adj.get(edges[i][1]).add(new Edge(edges[i][0], succProb[i]));
        }
        double[] best = new double[n];
        best[start_node] = 1.0;
        PriorityQueue<double[]> pq = new PriorityQueue<>((a, b) -> Double.compare(b[0], a[0]));
        pq.offer(new double[]{1.0, start_node});
        while (!pq.isEmpty()) {
            double[] cur = pq.poll();
            double pr = cur[0]; int u = (int) cur[1];
            if (u == end_node) return pr;
            if (pr < best[u]) continue;
            for (Edge e : adj.get(u)) {
                if (pr * e.p > best[e.to]) { best[e.to] = pr * e.p; pq.offer(new double[]{best[e.to], e.to}); }
            }
        }
        return 0.0;
    }

    public static void main(String[] args) {
        LC1514_PathWithMaxProbability sol = new LC1514_PathWithMaxProbability();
        System.out.println(sol.maxProbability(3, new int[][]{{0,1},{1,2},{0,2}}, new double[]{0.5,0.5,0.2}, 0, 2)); // 0.25
    }
}
