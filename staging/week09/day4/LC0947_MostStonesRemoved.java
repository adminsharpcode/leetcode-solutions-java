import java.util.*;

/**
 * Problem: 947. Most Stones Removed with Same Row or Column
 * Difficulty: Medium
 * Category: Hash Table, Depth-First Search, Union Find, Graph
 *
 * Algorithm:
 * Connect each stone's row and column (~c) via Union-Find; max removable = total stones - connected components.
 *
 * Time Complexity: O(N * alphaN)
 * Space Complexity: O(N)
 */
public class LC0947_MostStonesRemoved {
    private final Map<Integer, Integer> parent = new HashMap<>();

    public int removeStones(int[][] stones) {
        parent.clear();
        for (int[] s : stones) union(s[0], ~s[1]);
        Set<Integer> roots = new HashSet<>();
        for (int[] s : stones) roots.add(find(s[0]));
        return stones.length - roots.size();
    }

    private int find(int x) {
        parent.putIfAbsent(x, x);
        if (parent.get(x) != x) parent.put(x, find(parent.get(x)));
        return parent.get(x);
    }

    private void union(int a, int b) { parent.put(find(a), find(b)); }

    public static void main(String[] args) {
        LC0947_MostStonesRemoved sol = new LC0947_MostStonesRemoved();
        System.out.println(sol.removeStones(new int[][]{{0,0},{0,1},{1,0},{1,2},{2,1},{2,2}})); // 5
    }
}
