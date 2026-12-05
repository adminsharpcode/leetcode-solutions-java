import java.util.*;

/**
 * Problem: 802. Find Eventual Safe States
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Graph, Topological Sort
 *
 * Algorithm:
 * Three-state DFS (0 unvisited, 1 visiting, 2 safe) flagging nodes free of directed cycle reachability.
 *
 * Time Complexity: O(V + E)
 * Space Complexity: O(V)
 */
public class LC0802_FindEventualSafeStates {
    public List<Integer> eventualSafeNodes(int[][] graph) {
        int n = graph.length;
        int[] state = new int[n];
        List<Integer> res = new ArrayList<>();
        for (int i = 0; i < n; i++) if (isSafe(graph, i, state)) res.add(i);
        return res;
    }

    private boolean isSafe(int[][] g, int u, int[] state) {
        if (state[u] != 0) return state[u] == 2;
        state[u] = 1;
        for (int v : g[u]) if (!isSafe(g, v, state)) return false;
        state[u] = 2;
        return true;
    }

    public static void main(String[] args) {
        LC0802_FindEventualSafeStates sol = new LC0802_FindEventualSafeStates();
        System.out.println(sol.eventualSafeNodes(new int[][]{{1,2},{2,3},{5},{0},{5},{},{}})); // [2, 4, 5, 6]
    }
}
