import java.util.*;

/**
 * Problem: 684. Redundant Connection
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Union Find, Graph
 *
 * Algorithm:
 * Disjoint Set Union with path compression.
 * The first edge whose endpoints already share a root closes the unique cycle.
 *
 * Time Complexity: O(N * alphaN)
 * Space Complexity: O(N)
 */
public class LC0684_RedundantConnection {

    private int[] parent;

    public int[] findRedundantConnection(int[][] edges) {
        int n = edges.length;
        parent = new int[n + 1];
        for (int i = 1; i <= n; i++) parent[i] = i;

        for (int[] e : edges) {
            int ra = find(e[0]), rb = find(e[1]);
            if (ra == rb) return e;
            parent[ra] = rb;
        }
        return new int[0];
    }

    private int find(int x) {
        if (parent[x] != x) parent[x] = find(parent[x]);
        return parent[x];
    }

    public static void main(String[] args) {
        LC0684_RedundantConnection sol = new LC0684_RedundantConnection();
        System.out.println(Arrays.toString(sol.findRedundantConnection(new int[][]{{1,2},{1,3},{2,3}}))); // [2, 3]
    }
}
