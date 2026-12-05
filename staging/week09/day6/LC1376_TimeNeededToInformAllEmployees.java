import java.util.*;

/**
 * Problem: 1376. Time Needed to Inform All Employees
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Breadth-First Search
 *
 * Algorithm:
 * Build manager-to-subordinates tree and compute maximum cumulative informTime root-to-leaf path via DFS.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1376_TimeNeededToInformAllEmployees {
    public int numOfMinutes(int n, int headID, int[] manager, int[] informTime) {
        List<List<Integer>> subs = new ArrayList<>();
        for (int i = 0; i < n; i++) subs.add(new ArrayList<>());
        for (int i = 0; i < n; i++) if (manager[i] != -1) subs.get(manager[i]).add(i);
        return dfs(headID, subs, informTime);
    }

    private int dfs(int u, List<List<Integer>> subs, int[] time) {
        int maxChild = 0;
        for (int v : subs.get(u)) maxChild = Math.max(maxChild, dfs(v, subs, time));
        return time[u] + maxChild;
    }

    public static void main(String[] args) {
        LC1376_TimeNeededToInformAllEmployees sol = new LC1376_TimeNeededToInformAllEmployees();
        System.out.println(sol.numOfMinutes(6, 2, new int[]{2,2,-1,2,2,2}, new int[]{0,0,1,0,0,0})); // 1
    }
}
