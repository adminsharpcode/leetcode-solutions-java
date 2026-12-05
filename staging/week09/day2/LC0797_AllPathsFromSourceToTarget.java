import java.util.*;

/**
 * Problem: 797. All Paths From Source to Target
 * Difficulty: Medium
 * Category: Backtracking, Depth-First Search, Breadth-First Search, Graph
 *
 * Algorithm:
 * DAG DFS backtracking from vertex 0 enumerating every path terminating at vertex n - 1.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(N)
 */
public class LC0797_AllPathsFromSourceToTarget {
    public List<List<Integer>> allPathsSourceTarget(int[][] graph) {
        List<List<Integer>> res = new ArrayList<>();
        List<Integer> path = new ArrayList<>();
        path.add(0);
        dfs(graph, 0, path, res);
        return res;
    }

    private void dfs(int[][] g, int u, List<Integer> path, List<List<Integer>> res) {
        if (u == g.length - 1) { res.add(new ArrayList<>(path)); return; }
        for (int v : g[u]) {
            path.add(v);
            dfs(g, v, path, res);
            path.remove(path.size() - 1);
        }
    }

    public static void main(String[] args) {
        LC0797_AllPathsFromSourceToTarget sol = new LC0797_AllPathsFromSourceToTarget();
        System.out.println(sol.allPathsSourceTarget(new int[][]{{1,2},{3},{3},{}})); // [[0,1,3],[0,2,3]]
    }
}
