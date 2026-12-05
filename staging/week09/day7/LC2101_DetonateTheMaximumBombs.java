import java.util.*;

/**
 * Problem: 2101. Detonate the Maximum Bombs
 * Difficulty: Medium
 * Category: Array, Math, Depth-First Search, Breadth-First Search, Graph, Geometry
 *
 * Algorithm:
 * Build directed detonation graph where distance^2 <= radius^2 using long arithmetic; take max DFS reachability across sources.
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N^2)
 */
public class LC2101_DetonateTheMaximumBombs {
    public int maximumDetonation(int[][] bombs) {
        int n = bombs.length;
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                if (i == j) continue;
                long dx = bombs[i][0] - bombs[j][0], dy = bombs[i][1] - bombs[j][1], r = bombs[i][2];
                if (dx * dx + dy * dy <= r * r) adj.get(i).add(j);
            }
        }
        int best = 0;
        for (int i = 0; i < n; i++) best = Math.max(best, dfs(i, adj, new boolean[n]));
        return best;
    }

    private int dfs(int u, List<List<Integer>> adj, boolean[] vis) {
        vis[u] = true;
        int cnt = 1;
        for (int v : adj.get(u)) if (!vis[v]) cnt += dfs(v, adj, vis);
        return cnt;
    }

    public static void main(String[] args) {
        LC2101_DetonateTheMaximumBombs sol = new LC2101_DetonateTheMaximumBombs();
        System.out.println(sol.maximumDetonation(new int[][]{{2,1,3},{6,1,4}})); // 2
    }
}
