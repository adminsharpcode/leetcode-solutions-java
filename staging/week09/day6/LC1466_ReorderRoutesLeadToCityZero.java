import java.util.*;

/**
 * Problem: 1466. Reorder Routes to Make All Paths Lead to the City Zero
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Graph
 *
 * Algorithm:
 * Store directed edge flags (+1 away from city, 0 reverse) in undirected adjacency list; DFS from 0 counts +1 edges.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1466_ReorderRoutesLeadToCityZero {
    public int minReorder(int n, int[][] connections) {
        List<List<int[]>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] c : connections) {
            adj.get(c[0]).add(new int[]{c[1], 1});
            adj.get(c[1]).add(new int[]{c[0], 0});
        }
        return dfs(0, -1, adj);
    }

    private int dfs(int u, int parent, List<List<int[]>> adj) {
        int flips = 0;
        for (int[] nb : adj.get(u)) {
            if (nb[0] != parent) flips += nb[1] + dfs(nb[0], u, adj);
        }
        return flips;
    }

    public static void main(String[] args) {
        LC1466_ReorderRoutesLeadToCityZero sol = new LC1466_ReorderRoutesLeadToCityZero();
        System.out.println(sol.minReorder(6, new int[][]{{0,1},{1,3},{2,3},{4,0},{4,5}})); // 3
    }
}
