import java.util.*;

/**
 * Problem: 1192. Critical Connections in a Network
 * Difficulty: Hard
 * Category: Depth-First Search, Graph, Biconnected Component
 *
 * Algorithm:
 * Tarjan's Bridge-Finding DFS tracking discovery timestamp and lowest reachable ancestor time per vertex.
 *
 * Time Complexity: O(V + E)
 * Space Complexity: O(V + E)
 */
public class LC1192_CriticalConnectionsNetwork {
    private int timer = 0;

    public List<List<Integer>> criticalConnections(int n, List<List<Integer>> connections) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (List<Integer> e : connections) { adj.get(e.get(0)).add(e.get(1)); adj.get(e.get(1)).add(e.get(0)); }
        int[] disc = new int[n], low = new int[n];
        Arrays.fill(disc, -1);
        List<List<Integer>> bridges = new ArrayList<>();
        dfs(0, -1, adj, disc, low, bridges);
        return bridges;
    }

    private void dfs(int u, int parent, List<List<Integer>> adj, int[] disc, int[] low, List<List<Integer>> res) {
        disc[u] = low[u] = timer++;
        for (int v : adj.get(u)) {
            if (v == parent) continue;
            if (disc[v] == -1) {
                dfs(v, u, adj, disc, low, res);
                low[u] = Math.min(low[u], low[v]);
                if (low[v] > disc[u]) res.add(Arrays.asList(u, v));
            } else {
                low[u] = Math.min(low[u], disc[v]);
            }
        }
    }

    public static void main(String[] args) {
        LC1192_CriticalConnectionsNetwork sol = new LC1192_CriticalConnectionsNetwork();
        System.out.println(sol.criticalConnections(4, Arrays.asList(Arrays.asList(0,1),Arrays.asList(1,2),Arrays.asList(2,0),Arrays.asList(1,3))));
    }
}
