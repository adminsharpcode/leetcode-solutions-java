import java.util.*;

/**
 * Problem: 847. Shortest Path Visiting All Nodes
 * Difficulty: Hard
 * Category: Dynamic Programming, Bit Manipulation, Breadth-First Search, Graph
 *
 * Algorithm:
 * Multi-source state-space BFS tracking pairs (node, visitedBitmask) until bitmask == (1 << n) - 1.
 *
 * Time Complexity: O(N^2 * 2^N)
 * Space Complexity: O(N * 2^N)
 */
public class LC0847_ShortestPathVisitingAllNodes {
    public int shortestPathLength(int[][] graph) {
        int n = graph.length, full = (1 << n) - 1;
        if (n == 1) return 0;
        boolean[][] seen = new boolean[n][1 << n];
        Queue<int[]> q = new LinkedList<>();
        for (int i = 0; i < n; i++) {
            q.offer(new int[]{i, 1 << i});
            seen[i][1 << i] = true;
        }
        int steps = 0;
        while (!q.isEmpty()) {
            steps++;
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                int[] cur = q.poll();
                for (int nb : graph[cur[0]]) {
                    int nmask = cur[1] | (1 << nb);
                    if (nmask == full) return steps;
                    if (!seen[nb][nmask]) { seen[nb][nmask] = true; q.offer(new int[]{nb, nmask}); }
                }
            }
        }
        return 0;
    }

    public static void main(String[] args) {
        LC0847_ShortestPathVisitingAllNodes sol = new LC0847_ShortestPathVisitingAllNodes();
        System.out.println(sol.shortestPathLength(new int[][]{{1,2,3},{0},{0},{0}})); // 4
    }
}
