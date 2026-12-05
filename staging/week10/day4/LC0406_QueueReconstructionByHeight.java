import java.util.*;

/**
 * Problem: 406. Queue Reconstruction by Height
 * Difficulty: Medium
 * Category: Array, Greedy, Sorting
 *
 * Algorithm:
 * Sort descending by height (tiebreak ascending k) and insert greedily at index k.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC0406_QueueReconstructionByHeight {
    public int[][] reconstructQueue(int[][] people) {
        Arrays.sort(people, (a, b) -> a[0] != b[0] ? b[0] - a[0] : a[1] - b[1]);
        List<int[]> res = new ArrayList<>();
        for (int[] p : people) res.add(p[1], p);
        return res.toArray(new int[people.length][]);
    }

    public static void main(String[] args) {
        LC0406_QueueReconstructionByHeight sol = new LC0406_QueueReconstructionByHeight();
        System.out.println(Arrays.deepToString(sol.reconstructQueue(new int[][]{{7,0},{4,4},{7,1},{5,0},{6,1},{5,2}})));
    }
}
