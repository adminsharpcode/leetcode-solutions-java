import java.util.*;

/**
 * Problem: 398. Random Pick Index
 * Difficulty: Medium
 * Category: Hash Table, Math, Reservoir Sampling, Randomized
 *
 * Algorithm:
 * Pre-index occurrences of each value into Map<Integer, List<Integer>> for O(1) uniform random selection.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0398_RandomPickIndex {
    private final Map<Integer, List<Integer>> map = new HashMap<>();
    private final Random rand = new Random();

    public LC0398_RandomPickIndex(int[] nums) {
        for (int i = 0; i < nums.length; i++) map.computeIfAbsent(nums[i], k -> new ArrayList<>()).add(i);
    }

    public int pick(int target) {
        List<Integer> idxs = map.get(target);
        return idxs.get(rand.nextInt(idxs.size()));
    }

    public static void main(String[] args) {
        LC0398_RandomPickIndex sol = new LC0398_RandomPickIndex(new int[]{1, 2, 3, 3, 3});
        System.out.println(sol.pick(3));
    }
}
