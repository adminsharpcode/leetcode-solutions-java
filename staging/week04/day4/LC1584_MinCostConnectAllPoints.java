import java.util.*;

/**
 * Problem: 1584. Min Cost to Connect All Points
 * Difficulty: Medium
 * Category: Array, Union Find, Graph, Minimum Spanning Tree
 *
 * Algorithm:
 * Prim's dense-graph MST algorithm updating best distance to the growing tree without heap overhead.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC1584_MinCostConnectAllPoints {

    public int minCostConnectPoints(int[][] points) {
        int n = points.length;
        boolean[] inMST = new boolean[n];
        int[] minDist = new int[n];
        Arrays.fill(minDist, Integer.MAX_VALUE);
        minDist[0] = 0;
        int cost = 0;

        for (int step = 0; step < n; step++) {
            int u = -1;
            for (int i = 0; i < n; i++) {
                if (!inMST[i] && (u == -1 || minDist[i] < minDist[u])) u = i;
            }
            inMST[u] = true;
            cost += minDist[u];

            for (int v = 0; v < n; v++) {
                if (!inMST[v]) {
                    int dist = Math.abs(points[u][0] - points[v][0]) + Math.abs(points[u][1] - points[v][1]);
                    if (dist < minDist[v]) minDist[v] = dist;
                }
            }
        }
        return cost;
    }

    public static void main(String[] args) {
        LC1584_MinCostConnectAllPoints sol = new LC1584_MinCostConnectAllPoints();
        System.out.println(sol.minCostConnectPoints(new int[][]{{0,0},{2,2},{3,10},{5,2},{7,0}})); // 20
    }
}
