/**
 * Problem: 1791. Find Center of Star Graph
 * Difficulty: Easy
 * Category: Graph
 *
 * Algorithm:
 * The center of a star graph is the unique shared vertex appearing in both edges[0] and edges[1].
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC1791_FindCenterOfStarGraph {
    public int findCenter(int[][] edges) {
        return (edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]) ? edges[0][0] : edges[0][1];
    }

    public static void main(String[] args) {
        LC1791_FindCenterOfStarGraph sol = new LC1791_FindCenterOfStarGraph();
        System.out.println(sol.findCenter(new int[][]{{1,2},{2,3},{4,2}})); // 2
    }
}
