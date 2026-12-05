import java.util.*;

/**
 * Problem: 2360. Longest Cycle in a Graph
 * Difficulty: Hard
 * Category: Depth-First Search, Graph, Topological Sort
 *
 * Algorithm:
 * Functional graph walk tracking global discovery step; revisiting node from current traversal computes exact cycle length.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC2360_LongestCycleInAGraph {
    public int longestCycle(int[] edges) {
        int n = edges.length, step = 1, best = -1;
        int[] seenAt = new int[n];
        for (int i = 0; i < n; i++) {
            if (seenAt[i] != 0) continue;
            int startStep = step, u = i;
            while (u != -1 && seenAt[u] == 0) {
                seenAt[u] = step++;
                u = edges[u];
            }
            if (u != -1 && seenAt[u] >= startStep) best = Math.max(best, step - seenAt[u]);
        }
        return best;
    }

    public static void main(String[] args) {
        LC2360_LongestCycleInAGraph sol = new LC2360_LongestCycleInAGraph();
        System.out.println(sol.longestCycle(new int[]{3, 3, 4, 2, 3})); // 3
    }
}
