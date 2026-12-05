import java.util.*;

/**
 * Problem: 1462. Course Schedule IV
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Graph, Topological Sort
 *
 * Algorithm:
 * Floyd-Warshall transitive closure computes reachability matrix reach[i][j] for O(1) prerequisite queries.
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N^2)
 */
public class LC1462_CourseScheduleIV {
    public List<Boolean> checkIfPrerequisite(int numCourses, int[][] prerequisites, int[][] queries) {
        boolean[][] reach = new boolean[numCourses][numCourses];
        for (int[] p : prerequisites) reach[p[0]][p[1]] = true;
        for (int k = 0; k < numCourses; k++)
            for (int i = 0; i < numCourses; i++)
                if (reach[i][k])
                    for (int j = 0; j < numCourses; j++) reach[i][j] |= reach[k][j];
        List<Boolean> res = new ArrayList<>();
        for (int[] q : queries) res.add(reach[q[0]][q[1]]);
        return res;
    }

    public static void main(String[] args) {
        LC1462_CourseScheduleIV sol = new LC1462_CourseScheduleIV();
        System.out.println(sol.checkIfPrerequisite(2, new int[][]{{1,0}}, new int[][]{{0,1},{1,0}}));
    }
}
