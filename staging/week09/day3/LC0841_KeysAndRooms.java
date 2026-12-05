import java.util.*;

/**
 * Problem: 841. Keys and Rooms
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Graph
 *
 * Algorithm:
 * Iterative BFS/DFS starting from room 0 collecting keys until all n rooms are visited.
 *
 * Time Complexity: O(V + E)
 * Space Complexity: O(V)
 */
public class LC0841_KeysAndRooms {
    public boolean canVisitAllRooms(List<List<Integer>> rooms) {
        boolean[] vis = new boolean[rooms.size()];
        Queue<Integer> q = new LinkedList<>();
        vis[0] = true; q.offer(0); int seen = 1;
        while (!q.isEmpty()) {
            for (int key : rooms.get(q.poll())) {
                if (!vis[key]) { vis[key] = true; seen++; q.offer(key); }
            }
        }
        return seen == rooms.size();
    }

    public static void main(String[] args) {
        LC0841_KeysAndRooms sol = new LC0841_KeysAndRooms();
        System.out.println(sol.canVisitAllRooms(Arrays.asList(Arrays.asList(1), Arrays.asList(2), Collections.emptyList()))); // true
    }
}
