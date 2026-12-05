import java.util.*;

/**
 * Problem: 1129. Shortest Path with Alternating Colors
 * Difficulty: Medium
 * Category: Breadth-First Search, Graph
 *
 * Algorithm:
 * State BFS tracking (node, lastEdgeColor) starting from node 0 with both virtual color states.
 *
 * Time Complexity: O(V + E)
 * Space Complexity: O(V + E)
 */
public class LC1129_ShortestPathAlternatingColors {
    public int[] shortestAlternatingPaths(int n, int[][] redEdges, int[][] blueEdges) {
        List<List<Integer>> red = new ArrayList<>(), blue = new ArrayList<>();
        for (int i = 0; i < n; i++) { red.add(new ArrayList<>()); blue.add(new ArrayList<>()); }
        for (int[] e : redEdges) red.get(e[0]).add(e[1]);
        for (int[] e : blueEdges) blue.get(e[0]).add(e[1]);

        int[][] dist = new int[n][2];
        for (int[] row : dist) Arrays.fill(row, -1);
        dist[0][0] = dist[0][1] = 0;
        Queue<int[]> q = new LinkedList<>();
        q.offer(new int[]{0, 0}); q.offer(new int[]{0, 1});
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int u = cur[0], c = cur[1], nc = 1 - c;
            List<Integer> nexts = (nc == 0) ? red.get(u) : blue.get(u);
            for (int v : nexts) {
                if (dist[v][nc] == -1) {
                    dist[v][nc] = dist[u][c] + 1;
                    q.offer(new int[]{v, nc});
                }
            }
        }
        int[] ans = new int[n];
        for (int i = 0; i < n; i++) {
            if (dist[i][0] == -1 || dist[i][1] == -1) ans[i] = Math.max(dist[i][0], dist[i][1]);
            else ans[i] = Math.min(dist[i][0], dist[i][1]);
        }
        return ans;
    }

    public static void main(String[] args) {
        LC1129_ShortestPathAlternatingColors sol = new LC1129_ShortestPathAlternatingColors();
        System.out.println(Arrays.toString(sol.shortestAlternatingPaths(3, new int[][]{{0,1},{1,2}}, new int[][]{})));
    }
}
