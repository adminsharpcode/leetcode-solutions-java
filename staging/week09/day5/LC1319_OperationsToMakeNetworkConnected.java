/**
 * Problem: 1319. Number of Operations to Make Network Connected
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Union Find, Graph
 *
 * Algorithm:
 * Requires >= n - 1 cables; Union-Find counts connected components c and returns c - 1 cables to rewire.
 *
 * Time Complexity: O(E * alphaN)
 * Space Complexity: O(N)
 */
public class LC1319_OperationsToMakeNetworkConnected {
    private int[] parent;

    public int makeConnected(int n, int[][] connections) {
        if (connections.length < n - 1) return -1;
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        int comps = n;
        for (int[] c : connections) {
            int ra = find(c[0]), rb = find(c[1]);
            if (ra != rb) { parent[ra] = rb; comps--; }
        }
        return comps - 1;
    }

    private int find(int x) { return parent[x] == x ? x : (parent[x] = find(parent[x])); }

    public static void main(String[] args) {
        LC1319_OperationsToMakeNetworkConnected sol = new LC1319_OperationsToMakeNetworkConnected();
        System.out.println(sol.makeConnected(4, new int[][]{{0,1},{0,2},{1,2}})); // 1
    }
}
