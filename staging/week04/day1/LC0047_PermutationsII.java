import java.util.*;

/**
 * Problem: 47. Permutations II
 * Difficulty: Medium
 * Category: Array, Backtracking, Sorting
 *
 * Algorithm:
 * Sort nums first so identical elements become adjacent.
 * Backtrack with a boolean used array, skipping duplicate branches when nums[i] == nums[i-1] && !used[i-1].
 *
 * Time Complexity: O(N * N!)
 * Space Complexity: O(N)
 */
public class LC0047_PermutationsII {

    public List<List<Integer>> permuteUnique(int[] nums) {
        List<List<Integer>> res = new ArrayList<>();
        Arrays.sort(nums);
        backtrack(nums, new boolean[nums.length], new ArrayList<>(), res);
        return res;
    }

    private void backtrack(int[] nums, boolean[] used, List<Integer> cur, List<List<Integer>> res) {
        if (cur.size() == nums.length) {
            res.add(new ArrayList<>(cur));
            return;
        }
        for (int i = 0; i < nums.length; i++) {
            if (used[i]) continue;
            if (i > 0 && nums[i] == nums[i - 1] && !used[i - 1]) continue;
            used[i] = true;
            cur.add(nums[i]);
            backtrack(nums, used, cur, res);
            cur.remove(cur.size() - 1);
            used[i] = false;
        }
    }

    public static void main(String[] args) {
        LC0047_PermutationsII sol = new LC0047_PermutationsII();
        System.out.println(sol.permuteUnique(new int[]{1, 1, 2}));
    }
}
