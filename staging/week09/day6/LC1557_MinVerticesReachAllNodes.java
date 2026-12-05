import java.util.*;

/**
 * Problem: 1557. Minimum Number of Vertices to Reach All Nodes
 * Difficulty: Medium
 * Category: Graph
 *
 * Algorithm:
 * In a DAG, vertices with in-degree 0 form the unique minimal set capable of reaching every node.
 *
 * Time Complexity: O(V + E)
 * Space Complexity: O(V)
 */
public class LC1557_MinVerticesReachAllNodes {
    public List<Integer> findSmallestSetOfVertices(int n, List<List<Integer>> edges) {
        boolean[] hasIn = new boolean[n];
        for (List<Integer> e : edges) hasIn[e.get(1)] = true;
        List<Integer> res = new ArrayList<>();
        for (int i = 0; i < n; i++) if (!hasIn[i]) res.add(i);
        return res;
    }

    public static void main(String[] args) {
        LC1557_MinVerticesReachAllNodes sol = new LC1557_MinVerticesReachAllNodes();
        System.out.println(sol.findSmallestSetOfVertices(4, Arrays.asList(Arrays.asList(0,1), Arrays.asList(0,2))));
    }
}
