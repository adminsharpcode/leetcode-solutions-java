/**
 * Problem: 1971. Find if Path Exists in Graph
 * Difficulty: Easy
 * Category: Depth-First Search, Breadth-First Search, Union Find, Graph
 *
 * Algorithm:
 * Union-Find joins undirected edges and returns find(source) == find(destination).
 *
 * Time Complexity: O(E * alphaN)
 * Space Complexity: O(N)
 */
public class LC1971_FindIfPathExistsInGraph {
    private int[] parent;

    public boolean validPath(int n, int[][] edges, int source, int destination) {
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        for (int[] e : edges) parent[find(e[0])] = find(e[1]);
        return find(source) == find(destination);
    }

    private int find(int x) { return parent[x] == x ? x : (parent[x] = find(parent[x])); }

    public static void main(String[] args) {
        LC1971_FindIfPathExistsInGraph sol = new LC1971_FindIfPathExistsInGraph();
        System.out.println(sol.validPath(3, new int[][]{{0,1},{1,2},{2,0}}, 0, 2)); // true
    }
}
