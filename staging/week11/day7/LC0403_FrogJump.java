import java.util.*;

/**
 * Problem: 403. Frog Jump
 * Difficulty: Hard
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Map each stone coordinate to reachable incoming jump lengths {k-1, k, k+1} dynamically.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0403_FrogJump {
    public boolean canCross(int[] stones) {
        Map<Integer, Set<Integer>> reach = new HashMap<>();
        for (int s : stones) reach.put(s, new HashSet<>());
        reach.get(0).add(0);
        for (int s : stones) {
            for (int k : reach.get(s)) {
                for (int step = k - 1; step <= k + 1; step++) {
                    if (step > 0 && reach.containsKey(s + step)) reach.get(s + step).add(step);
                }
            }
        }
        return !reach.get(stones[stones.length - 1]).isEmpty();
    }

    public static void main(String[] args) {
        LC0403_FrogJump sol = new LC0403_FrogJump();
        System.out.println(sol.canCross(new int[]{0,1,3,5,6,8,12,17})); // true
    }
}
