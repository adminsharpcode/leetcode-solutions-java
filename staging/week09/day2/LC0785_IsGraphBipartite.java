import java.util.*;

/**
 * Problem: 785. Is Graph Bipartite?
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Union Find, Graph
 *
 * Algorithm:
 * 2-color BFS across each uncolored connected component rejecting adjacent nodes with identical color.
 *
 * Time Complexity: O(V + E)
 * Space Complexity: O(V)
 */
public class LC0785_IsGraphBipartite {
    public boolean isBipartite(int[][] graph) {
        int n = graph.length;
        int[] color = new int[n];
        for (int i = 0; i < n; i++) {
            if (color[i] != 0) continue;
            Queue<Integer> q = new LinkedList<>();
            q.offer(i); color[i] = 1;
            while (!q.isEmpty()) {
                int u = q.poll();
                for (int v : graph[u]) {
                    if (color[v] == 0) { color[v] = -color[u]; q.offer(v); }
                    else if (color[v] == color[u]) return false;
                }
            }
        }
        return true;
    }

    public static void main(String[] args) {
        LC0785_IsGraphBipartite sol = new LC0785_IsGraphBipartite();
        System.out.println(sol.isBipartite(new int[][]{{1,3},{0,2},{1,3},{0,2}})); // true
    }
}
