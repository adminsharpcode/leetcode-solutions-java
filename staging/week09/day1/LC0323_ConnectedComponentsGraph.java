/**
 * Problem: 323. Number of Connected Components in an Undirected Graph
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Union Find, Graph
 *
 * Algorithm:
 * Disjoint Set Union decrementing component count per successful union of distinct roots.
 *
 * Time Complexity: O(E * alphaN)
 * Space Complexity: O(N)
 */
public class LC0323_ConnectedComponentsGraph {
    private int[] parent;

    public int countComponents(int n, int[][] edges) {
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        int count = n;
        for (int[] e : edges) {
            int ra = find(e[0]), rb = find(e[1]);
            if (ra != rb) { parent[ra] = rb; count--; }
        }
        return count;
    }

    private int find(int x) { return parent[x] == x ? x : (parent[x] = find(parent[x])); }

    public static void main(String[] args) {
        LC0323_ConnectedComponentsGraph sol = new LC0323_ConnectedComponentsGraph();
        System.out.println(sol.countComponents(5, new int[][]{{0,1},{1,2},{3,4}})); // 2
    }
}
